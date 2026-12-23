# -*- coding: utf-8 -*-
"""round-005 候选 1 · 阶段 3 v0.2 补充分析（回应 Gate B P0/P1）。

只读 阶段2-Eurostat事故趋同/accident_rates_panel.csv 与 country_groups.csv（不联网、不改原结果），
产出 results_v02_supplement.json，包含：
  A. 年度离散度趋势 HAC(Newey-West, lag=2) SE/CI + 国家整群 bootstrap(2000, seed=20261223) CI
  B. 固定 28 国平衡样本的 Theil 三分位分解（全年份同一样本）+ HAC/bootstrap 趋势
  C. 断点旗标敏感性：剔除 b/p 旗标观测后的离散度趋势（逐年报告有效国家数）
  D. 横截面 beta 影响诊断：留一法、剔除 France、bootstrap CI
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

HERE = Path(__file__).resolve().parent
S2 = HERE.parent / "阶段2-Eurostat事故趋同"
PANEL = pd.read_csv(S2 / "accident_rates_panel.csv")
GROUPS = pd.read_csv(S2 / "country_groups.csv")
OUT = HERE / "results_v02_supplement.json"
SEED = 20261223
B = 2000
YEARS = list(range(2008, 2025))
METRICS = {"fatal": "fatal_rate", "nonfatal": "nonfatal_rate"}

panel = PANEL.copy()
for col in ["fatal_rate", "nonfatal_rate"]:
    panel.loc[panel[col] == 0, col] = np.nan  # 主口径零值按缺失


def cv(v):
    v = np.asarray(v, float)
    return float(v.std(ddof=0) / v.mean())


def theil_t(v):
    v = np.asarray(v, float)
    r = v / v.mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(r > 0, r * np.log(np.where(r > 0, r, 1.0)), 0.0)
    return float(t.mean())


def sd_log(v):
    v = np.asarray(v, float)
    return float(np.log(v[v > 0]).std(ddof=0))


def theil_decomp(v, grp):
    v = np.asarray(v, float)
    grp = np.asarray(grp)
    n = len(v)
    mu = v.mean()
    tot = theil_t(v)
    bet = wit = 0.0
    for g in sorted(set(grp)):
        vg = v[grp == g]
        share = vg.sum() / (mu * n)
        bet += share * np.log(vg.mean() / mu)
        wit += share * theil_t(vg)
    return tot, float(bet), float(wit)


def ols_slope(x, y):
    X = sm.add_constant(np.asarray(x, float))
    m = sm.OLS(np.asarray(y, float), X).fit()
    return float(m.params[1]), float(m.bse[1]), float(m.pvalues[1])


def trend_inference(years, values, hac_lag=2):
    x = np.asarray(years, float)
    y = np.asarray(values, float)
    X = sm.add_constant(x)
    m = sm.OLS(y, X).fit()
    slope, se, p = float(m.params[1]), float(m.bse[1]), float(m.pvalues[1])
    mh = sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": hac_lag})
    hse, hp = float(mh.bse[1]), float(mh.pvalues[1])
    ci = mh.conf_int()[1]
    return {
        "slope": round(slope, 5), "se_ols": round(se, 5), "p_ols": round(p, 5),
        "se_hac": round(hse, 5), "p_hac": round(hp, 5),
        "ci95_hac": [round(float(ci[0]), 5), round(float(ci[1]), 5)],
        "r2": round(float(m.rsquared), 3), "n_years": int(len(x)),
    }


def country_bootstrap_trend(df, col, measure, years=YEARS, nboot=B):
    """国家整群 bootstrap：有放回抽 31 国，重算逐年离散度与 OLS 斜率，返回百分位 CI 与双侧 p。"""
    rng = np.random.default_rng(SEED)
    countries = sorted(df["geo"].unique())
    piv = df.pivot(index="geo", columns="year", values=col)
    vals = piv.values  # rows=countries, cols=years
    slopes = []
    for _ in range(nboot):
        idx = rng.integers(0, len(countries), len(countries))
        s = []
        for j, t in enumerate(years):
            v = vals[idx, j]
            v = v[~np.isnan(v)]
            if len(v) < 2:
                s.append(np.nan)
                continue
            if measure == "cv":
                s.append(cv(v))
            elif measure == "theil":
                s.append(theil_t(v))
            else:
                s.append(sd_log(v))
        s = np.asarray(s, float)
        ok = ~np.isnan(s)
        if ok.sum() < 5:
            continue
        b = np.polyfit(np.asarray(years, float)[ok], s[ok], 1)[0]
        slopes.append(b)
    slopes = np.asarray(slopes)
    lo, hi = np.percentile(slopes, [2.5, 97.5])
    boot_p = 2 * min((slopes >= 0).mean(), (slopes <= 0).mean())
    return {"n_boot": int(len(slopes)), "ci95_boot": [round(float(lo), 5), round(float(hi), 5)],
            "boot_sd": round(float(slopes.std(ddof=1)), 5),
            "boot_p_two_sided": round(float(boot_p), 4)}


def series_stat(df, col, measure):
    ys, vs = [], []
    for t in YEARS:
        v = df.loc[df["year"] == t, col].dropna().values
        if len(v) < 2:
            continue
        ys.append(t)
        vs.append({"cv": cv, "theil": theil_t, "sd_log": sd_log}[measure](v))
    return ys, vs


out = {"generated": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
       "seed": SEED, "bootstrap_reps": B,
       "note": "v0.2 supplementary analyses responding to Gate B P0/P1; source panel unchanged.",
       "A_dispersion_trend_inference": {},
       "B_fixed_sample_theil_decomp": {},
       "C_break_flag_sensitivity": {},
       "D_beta_influence": {}}

# ---------- A. 离散度趋势 HAC + 国家整群 bootstrap ----------
for metric, col in METRICS.items():
    out["A_dispersion_trend_inference"][metric] = {}
    for meas in ["cv", "theil", "sd_log"]:
        ys, vs = series_stat(panel, col, meas)
        res = trend_inference(ys, vs)
        res.update(country_bootstrap_trend(panel, col, meas))
        res["value_2008"] = round(vs[0], 4)
        res["value_2024"] = round(vs[-1], 4)
        out["A_dispersion_trend_inference"][metric][meas] = res

# 分解分量趋势（基线三分位）的 HAC + 国家整群 bootstrap
def decomp_series(df, metric, grp_col, fixed_group=None):
    col = METRICS[metric]
    d = df[["geo", "year", col]].rename(columns={col: "rate"}).merge(
        GROUPS[["geo", grp_col]].rename(columns={grp_col: "grp"}), on="geo", how="inner")
    d = d[d["grp"].notna() & (d["grp"] != "unassigned")]
    by = {}
    for t in YEARS:
        g = d[d["year"] == t].dropna(subset=["rate"])
        if len(g) < 6 or g["grp"].nunique() < 2:
            continue
        tot, bet, wit = theil_decomp(g["rate"].values, g["grp"].values)
        by[t] = {"n": int(len(g)), "total": tot, "between": bet, "within": wit}
    return by

for metric in METRICS:
    grp_col = f"{metric}_tertile"
    by = decomp_series(panel, metric, grp_col)
    ys = sorted(by)
    blk = {}
    for comp in ["between", "within", "total"]:
        vals = [by[t][comp] for t in ys]
        r = trend_inference(ys, vals)
        blk[comp] = r
    out["A_dispersion_trend_inference"][f"{metric}_tertile_decomp"] = {
        "between_2008": round(by[2008]["between"], 4), "between_2024": round(by[2024]["between"], 4),
        "within_2008": round(by[2008]["within"], 4), "within_2024": round(by[2024]["within"], 4),
        "trend": blk}

# ---------- B. 固定 28 国平衡样本分解 ----------
bal = sorted(set(PANEL["geo"]) - set(
    PANEL.loc[(PANEL["fatal_rate"].isna()) | (PANEL["nonfatal_rate"].isna()) |
              (PANEL["fatal_rate"] == 0) | (PANEL["nonfatal_rate"] == 0), "geo"]))
# 与阶段2 balanced_panel 保持一致（17 年两指标全有且无零）
piv_f = panel.pivot(index="geo", columns="year", values="fatal_rate")
piv_n = panel.pivot(index="geo", columns="year", values="nonfatal_rate")
bal = sorted(set(piv_f.dropna().index) & set(piv_n.dropna().index))
assert len(bal) == 28, len(bal)
bdf = panel[panel["geo"].isin(bal)].copy()
# 固定平衡样本的基线三分位（按该 28 国 2008 值）
for metric, col in METRICS.items():
    base = bdf[bdf["year"] == 2008].set_index("geo")[col]
    order = base.sort_values().index
    n = len(order)
    tert = {}
    for i, g in enumerate(order):
        tert[g] = "low" if i < n / 3 else ("mid" if i < 2 * n / 3 else "high")
    bdf[f"{metric}_bal_tertile"] = bdf["geo"].map(tert)
    grp = bdf[["geo", f"{metric}_bal_tertile"]].rename(columns={f"{metric}_bal_tertile": "grp"}).drop_duplicates()
    d = bdf[["geo", "year", col]].rename(columns={col: "rate"}).merge(grp, on="geo")
    by = {}
    for t in YEARS:
        g = d[d["year"] == t].dropna(subset=["rate"])
        tot, bet, wit = theil_decomp(g["rate"].values, g["grp"].values)
        by[t] = {"n": int(len(g)), "total": tot, "between": bet, "within": wit,
                 "between_share_pct": round(100 * bet / tot, 1)}
    ys = sorted(by)
    blk = {"n_countries": 28, "countries": bal,
           "group_sizes": {k: int((bdf[bdf["year"] == 2008][f"{metric}_bal_tertile"] == k).sum())
                           for k in ["low", "mid", "high"]},
           "2008": {k: round(v, 4) if isinstance(v, float) else v for k, v in by[2008].items()},
           "2024": {k: round(v, 4) if isinstance(v, float) else v for k, v in by[2024].items()},
           "trend": {}}
    for comp in ["between", "within", "total"]:
        blk["trend"][comp] = trend_inference(ys, [by[t][comp] for t in ys])
    out["B_fixed_sample_theil_decomp"][metric] = blk

# ---------- C. 断点旗标敏感性 ----------
for metric, col in METRICS.items():
    fcol = f"{metric}_flag"
    keep = panel[~(PANEL[fcol].fillna("").str.contains("b|p", regex=True))]
    # 逐年有效国家数
    n_by_year = {int(t): int(keep.loc[keep["year"] == t, col].notna().sum()) for t in YEARS}
    use_years = [t for t in YEARS if n_by_year[t] >= 10]
    res = {"n_obs_removed": int(PANEL[fcol].fillna("").str.contains("b|p", regex=True).sum()),
           "n_by_year_after_exclusion": n_by_year,
           "years_used": use_years, "measures": {}}
    for meas in ["cv", "theil", "sd_log"]:
        ys, vs = [], []
        for t in use_years:
            v = keep.loc[keep["year"] == t, col].dropna().values
            ys.append(t)
            vs.append({"cv": cv, "theil": theil_t, "sd_log": sd_log}[meas](v))
        res["measures"][meas] = trend_inference(ys, vs)
        res["measures"][meas]["value_first"] = round(vs[0], 4)
        res["measures"][meas]["value_last"] = round(vs[-1], 4)
        res["measures"][meas]["first_year"] = ys[0]
        res["measures"][meas]["last_year"] = ys[-1]
    # 额外：仅剔除 2020 以外年份的 b/p 旗标（保留 2020 全部）
    keep2 = panel[~((PAT := PANEL[fcol].fillna("").str.contains("b|p", regex=True)) &
                    (panel["year"] != 2020))]
    res2 = {}
    for meas in ["cv", "theil", "sd_log"]:
        ys, vs = [], []
        for t in YEARS:
            v = keep2.loc[keep2["year"] == t, col].dropna().values
            if len(v) < 10:
                continue
            ys.append(t)
            vs.append({"cv": cv, "theil": theil_t, "sd_log": sd_log}[meas](v))
        res2[meas] = trend_inference(ys, vs)
        res2[meas]["n_years"] = len(ys)
    res["exclude_flags_except_2020"] = res2
    out["C_break_flag_sensitivity"][metric] = res

# ---------- D. 横截面 beta 影响诊断 ----------
for metric, col in METRICS.items():
    a = panel[(panel["year"] == 2008) & (panel[col] > 0)].set_index("geo")[col]
    b = panel[(panel["year"] == 2024) & (panel[col] > 0)].set_index("geo")[col]
    common = sorted(set(a.index) & set(b.index))
    x = np.log(a[common].values.astype(float))
    y = np.log(b[common].values.astype(float)) - x
    X = sm.add_constant(x)
    m = sm.OLS(y, X).fit()
    slope = float(m.params[1])
    # 留一法
    loo = {}
    for i, g in enumerate(common):
        mask = np.ones(len(common), bool)
        mask[i] = False
        mm = sm.OLS(y[mask], X[mask]).fit()
        loo[g] = round(float(mm.params[1]), 4)
    loo_arr = np.array(list(loo.values()))
    most = max(loo, key=lambda g: abs(loo[g] - slope))
    # 剔除 France
    nofr = [i for i, g in enumerate(common) if g != "FR"]
    m_nofr = sm.OLS(y[nofr], X[nofr]).fit()
    # 配对 bootstrap 2000
    rng = np.random.default_rng(SEED)
    bs = []
    n = len(common)
    for _ in range(B):
        idx = rng.integers(0, n, n)
        if len(set(idx)) < 5:
            continue
        try:
            mb = sm.OLS(y[idx], X[idx]).fit()
            bs.append(float(mb.params[1]))
        except Exception:
            pass
    bs = np.asarray(bs)
    out["D_beta_influence"][metric] = {
        "n": int(n), "countries": common,
        "slope": round(slope, 4), "se_ols": round(float(m.bse[1]), 4),
        "p_ols": round(float(m.pvalues[1]), 4),
        "boot_ci95": [round(float(np.percentile(bs, 2.5)), 4), round(float(np.percentile(bs, 97.5)), 4)],
        "boot_p_two_sided": round(float(2 * min((bs >= 0).mean(), (bs <= 0).mean())), 4),
        "loo_slope_min": round(float(loo_arr.min()), 4), "loo_slope_max": round(float(loo_arr.max()), 4),
        "most_influential_country": most,
        "slope_excluding_that_country": loo[most],
        "slope_excluding_FR": round(float(m_nofr.params[1]), 4),
        "se_excluding_FR": round(float(m_nofr.bse[1]), 4),
        "p_excluding_FR": round(float(m_nofr.pvalues[1]), 4),
        "loo_all": loo,
    }

OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("OK ->", OUT)
for metric in ["fatal", "nonfatal"]:
    a = out["A_dispersion_trend_inference"][metric]
    print(metric, "CV slope", a["cv"]["slope"], "HAC p", a["cv"]["p_hac"],
          "boot CI", a["cv"]["ci95_boot"])
    print("  Theil", a["theil"]["slope"], "HAC p", a["theil"]["p_hac"], "boot CI", a["theil"]["ci95_boot"])
    print("  sd_log", a["sd_log"]["slope"], "HAC p", a["sd_log"]["p_hac"], "boot CI", a["sd_log"]["ci95_boot"])
    bm = out["B_fixed_sample_theil_decomp"][metric]
    print("  fixed28 2008 between", bm["2008"]["between"], "2024", bm["2024"]["between"],
          "slope p_hac", bm["trend"]["between"]["p_hac"])
    cm = out["C_break_flag_sensitivity"][metric]
    print("  break-excl CV p_hac", cm["measures"]["cv"]["p_hac"], "n_years", cm["measures"]["cv"]["n_years"])
    dm = out["D_beta_influence"][metric]
    print("  beta", dm["slope"], "boot CI", dm["boot_ci95"], "excl FR", dm["slope_excluding_FR"])
