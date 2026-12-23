# -*- coding: utf-8 -*-
"""round-005 候选 1 · 阶段 2：Eurostat ESAW 欧洲工作事故发生率跨国趋同（2008–2024）。

只读 阶段1-Eurostat事故趋同/_cache/ 的 JSON-stat 原始响应（不联网），
产出：
  accident_rates_panel.csv  31 国 × 17 年 × 2 指标（致死 / 非致死）率值 + 旗标
  country_groups.csv        国别固定分组：2008 初年率三分位（29 国）+ EU 队列
  results.json              样本口径、Theil 分解、sigma/beta 轨迹、平衡面板与敏感性

主口径（沿用阶段 1 简报）：
  hsw_n2_02 致死事故发生率、hsw_n2_01 非致死事故发生率，unit=RT_INC，nace_r2=TOTAL，
  geo = 31 个两字母国别码（剔除 EU27_2020/EU28/EU27_2007/EU15 汇总码），time 2008–2024。
  零值 5 格（IS 致死 2011/2012/2013/2021、非致死 2021）在对数变换与率比中按缺失处理，
  其余主分析保留零值原值（Theil / CV / 均值在水平尺度即可处理零）。
  Theil 分解把跨国不平等拆成「组间」+「组内」：
    组 = 2008 初年率三分位（高/中/低，29 个有 2008 值的国家）或 EU 队列（EU15 去 UK 14 / EU13 / 其他 4）。
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

HERE = Path(__file__).resolve().parent
CACHE = HERE.parent / "阶段1-Eurostat事故趋同" / "_cache"
OUT = HERE / "results.json"
PANEL_CSV = HERE / "accident_rates_panel.csv"
GROUPS_CSV = HERE / "country_groups.csv"

YEARS = list(range(2008, 2025))
AGG_CODES = {"EU27_2020", "EU28", "EU27_2007", "EU15"}
DATASETS = {
    "fatal": "hsw_n2_02_RT_INC_TOTAL.json",
    "nonfatal": "hsw_n2_01_RT_INC_TOTAL_T.json",
}
# Eurostat 两字母码 → World Bank ISO3（收入组用；31 国本次全为 HIC，仅留作核对字段）
ISO3 = {
    "BE": "BEL", "BG": "BGR", "CZ": "CZE", "DK": "DNK", "DE": "DEU", "EE": "EST",
    "IE": "IRL", "EL": "GRC", "ES": "ESP", "FR": "FRA", "HR": "HRV", "IT": "ITA",
    "CY": "CYP", "LV": "LVA", "LT": "LTU", "LU": "LUX", "HU": "HUN", "MT": "MLT",
    "NL": "NLD", "AT": "AUT", "PL": "POL", "PT": "PRT", "RO": "ROU", "SI": "SVN",
    "SK": "SVK", "FI": "FIN", "SE": "SWE", "IS": "ISL", "NO": "NOR", "CH": "CHE",
    "UK": "GBR",
}
EU13 = {"BG", "CZ", "EE", "HR", "CY", "LV", "LT", "HU", "MT", "PL", "RO", "SI", "SK"}
EU15_NO_UK = {"BE", "DK", "DE", "IE", "EL", "ES", "FR", "IT", "LU", "NL", "AT", "PT", "FI", "SE"}
OTHER = {"IS", "NO", "CH", "UK"}


def unpack_jsonstat(path):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    ids, sizes = d["id"], d["size"]
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        idx = d["dimension"][dim]["category"]["index"]
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append({"geo": rec["geo"], "year": int(rec["time"]), "rate": float(v), "flag": ""})
    st = d.get("status", {}) or {}
    for k, f in st.items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        if len(rec["geo"]) == 2 and rec["geo"].isalpha():
            for r in rows:
                if r["geo"] == rec["geo"] and r["year"] == int(rec["time"]) and not r["flag"]:
                    r["flag"] = f
                    break
    df = pd.DataFrame(rows)
    df = df[~df["geo"].isin(AGG_CODES) & df["geo"].str.len().eq(2)]
    return df, d.get("updated")


def theil_t(y):
    y = np.asarray(y, float)
    n = len(y)
    mu = y.mean()
    r = y / mu
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = np.where(r > 0, r * np.log(np.where(r > 0, r, 1.0)), 0.0)
    return float(terms.mean())


def theil_decomp(y, groups):
    """把 Theil T 拆成 between + within；groups 与 y 等长。返回 (total, between, within)。"""
    y = np.asarray(y, float)
    groups = np.asarray(groups)
    mu = y.mean()
    n = len(y)
    total = theil_t(y)
    between = 0.0
    within = 0.0
    for g in sorted(set(groups)):
        yg = y[groups == g]
        ng = len(yg)
        share = yg.sum() / (mu * n)
        between += share * np.log((yg.mean()) / mu)
        within += share * theil_t(yg)
    return total, float(between), float(within)


def ols_trend(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    X = sm.add_constant(x)
    m = sm.OLS(y, X).fit()
    return {
        "slope": round(float(m.params[1]), 5),
        "se": round(float(m.bse[1]), 5),
        "p": round(float(m.pvalues[1]), 5),
        "r2": round(float(m.rsquared), 3),
        "n": int(len(x)),
    }


def cross_section_stats(df, years):
    out = {}
    for t in years:
        g = df[df["year"] == t].dropna(subset=["rate"])
        v = g["rate"].values
        if len(v) == 0:
            continue
        mu = float(v.mean())
        sd = float(v.std(ddof=0))
        lv = np.log(v[v > 0])
        out[str(t)] = {
            "n": int(len(v)),
            "mean": round(mu, 3),
            "median": round(float(np.median(v)), 3),
            "sd": round(sd, 3),
            "cv": round(sd / mu, 3) if mu else None,
            "theil": round(theil_t(v), 4),
            "sd_log": round(float(lv.std(ddof=0)), 4) if len(lv) > 1 else None,
            "min": round(float(v.min()), 2),
            "max": round(float(v.max()), 2),
        }
    return out


def build():
    fatal, upd_f = unpack_jsonstat(CACHE / DATASETS["fatal"])
    nonfatal, upd_nf = unpack_jsonstat(CACHE / DATASETS["nonfatal"])
    fatal = fatal.rename(columns={"rate": "fatal_rate", "flag": "fatal_flag"})
    nonfatal = nonfatal.rename(columns={"rate": "nonfatal_rate", "flag": "nonfatal_flag"})
    panel = fatal.merge(nonfatal, on=["geo", "year"], how="outer")
    # 两指标缺失格完全一致时 merge 后这些格整行不存在：补成 31×17 完整网格
    grid = pd.MultiIndex.from_product(
        [sorted(panel["geo"].unique()), YEARS], names=["geo", "year"]).to_frame(index=False)
    panel = grid.merge(panel, on=["geo", "year"], how="left").sort_values(["geo", "year"])

    # --- 样本口径断言 ---
    n_countries = panel["geo"].nunique()
    assert len(panel) == 31 * 17, len(panel)
    assert n_countries == 31, n_countries
    assert panel["year"].min() == 2008 and panel["year"].max() == 2024
    miss = {
        "fatal_missing": int(panel["fatal_rate"].isna().sum()),
        "nonfatal_missing": int(panel["nonfatal_rate"].isna().sum()),
    }
    assert miss["fatal_missing"] == 12 and miss["nonfatal_missing"] == 12, miss
    zeros = {
        "fatal_zero": panel.loc[panel["fatal_rate"] == 0, ["geo", "year"]].astype(str).values.tolist(),
        "nonfatal_zero": panel.loc[panel["nonfatal_rate"] == 0, ["geo", "year"]].astype(str).values.tolist(),
    }
    assert len(zeros["fatal_zero"]) == 4 and len(zeros["nonfatal_zero"]) == 1, zeros

    panel.to_csv(PANEL_CSV, index=False, encoding="utf-8-sig")

    # 主分析口径：零值按缺失处理（与阶段 1 clean = rate > 0 一致）；原始含零值保留在 CSV 与敏感性里
    raw_panel = panel.copy()
    analysis = panel.copy()
    analysis.loc[analysis["fatal_rate"] == 0, "fatal_rate"] = np.nan
    analysis.loc[analysis["nonfatal_rate"] == 0, "nonfatal_rate"] = np.nan
    panel = analysis

    # --- 固定分组 ---
    base = panel[panel["year"] == 2008].set_index("geo")
    rows = []
    for geo, g in panel.groupby("geo"):
        f08 = base.loc[geo, "fatal_rate"] if geo in base.index else None
        n08 = base.loc[geo, "nonfatal_rate"] if geo in base.index else None
        cohort = "EU13" if geo in EU13 else ("EU15_noUK" if geo in EU15_NO_UK else "other")
        rows.append({"geo": geo, "iso3": ISO3[geo], "cohort": cohort,
                     "fatal_2008": None if f08 is None or pd.isna(f08) else f08,
                     "nonfatal_2008": None if n08 is None or pd.isna(n08) else n08})
    groups = pd.DataFrame(rows).sort_values("geo")

    # 初年率三分位（只给有 2008 值的国家；n=29）
    for metric, col in [("fatal", "fatal_2008"), ("nonfatal", "nonfatal_2008")]:
        obs = groups[groups[col].notna()].copy()
        obs = obs.sort_values(col)
        obs["tertile"] = pd.qcut(obs[col].rank(method="first"), 3, labels=["low", "mid", "high"])
        m = dict(zip(obs["geo"], obs["tertile"].astype(str)))
        groups[f"{metric}_tertile"] = groups["geo"].map(m).fillna("unassigned")
    groups.to_csv(GROUPS_CSV, index=False, encoding="utf-8-sig")

    # --- 逐年横截面 + Theil 分解 ---
    out = {"generated": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M"),
           "data_sources": {"fatal_updated": upd_f, "nonfatal_updated": upd_nf,
                             "cache_dir": str(CACHE)},
           "sample": {"n_countries": n_countries, "years": [2008, 2024],
                      "missing": miss, "zeros": zeros}}

    for metric, col in [("fatal", "fatal_rate"), ("nonfatal", "nonfatal_rate")]:
        df = panel[["geo", "year", col]].rename(columns={col: "rate"})
        cs = cross_section_stats(df, YEARS)

        # Theil 趋势（全样本横截面）
        yrs = sorted(int(y) for y in cs)
        theil_series = [cs[str(y)]["theil"] for y in yrs]
        cs["theil_trend"] = ols_trend(yrs, theil_series)
        cv_series = [cs[str(y)]["cv"] for y in yrs]
        cs["cv_trend"] = ols_trend(yrs, cv_series)
        sdl_series = [cs[str(y)]["sd_log"] for y in yrs]
        cs["sd_log_trend"] = ols_trend(yrs, sdl_series)

        # (a) 按 2008 初年率三分位分解（n=29 有基线国家；逐年按当年实有）
        tt = groups[["geo", f"{metric}_tertile"]].rename(columns={f"{metric}_tertile": "grp"})
        dfa = df.merge(tt, on="geo", how="inner")
        dfa = dfa[dfa["grp"] != "unassigned"]
        dec_t, dec_trend = {}, {}
        for t in YEARS:
            g = dfa[(dfa["year"] == t)].dropna(subset=["rate"])
            if len(g) < 6 or g["grp"].nunique() < 2:
                continue
            tot, bet, wit = theil_decomp(g["rate"].values, g["grp"].values)
            assert abs(tot - (bet + wit)) < 1e-8
            dec_t[str(t)] = {"n": int(len(g)), "total": round(tot, 4),
                             "between": round(bet, 4), "within": round(wit, 4),
                             "between_share_pct": round(100 * bet / tot, 1) if tot > 0 else None}
        for y in dec_t:
            pass
        ys = sorted(int(y) for y in dec_t)
        dec_trend = {
            "between": ols_trend(ys, [dec_t[str(y)]["between"] for y in ys]),
            "within": ols_trend(ys, [dec_t[str(y)]["within"] for y in ys]),
            "total": ols_trend(ys, [dec_t[str(y)]["total"] for y in ys]),
        }

        # (b) 按 EU 队列分解（全 31 国，逐年实有）
        dc = df.merge(groups[["geo", "cohort"]], on="geo", how="inner")
        dec_c, dec_c_trend = {}, {}
        for t in YEARS:
            g = dc[(dc["year"] == t)].dropna(subset=["rate"])
            tot, bet, wit = theil_decomp(g["rate"].values, g["cohort"].values)
            assert abs(tot - (bet + wit)) < 1e-8
            dec_c[str(t)] = {"n": int(len(g)), "n_groups": int(g["cohort"].nunique()),
                             "total": round(tot, 4), "between": round(bet, 4),
                             "within": round(wit, 4),
                             "between_share_pct": round(100 * bet / tot, 1) if tot > 0 else None}
        ys = sorted(int(y) for y in dec_c)
        dec_c_trend = {
            "between": ols_trend(ys, [dec_c[str(y)]["between"] for y in ys]),
            "within": ols_trend(ys, [dec_c[str(y)]["within"] for y in ys]),
            "between_share_pct": ols_trend(ys, [dec_c[str(y)]["between_share_pct"] for y in ys]),
        }

        out[metric] = {"cross_section": cs,
                       "theil_decomp_baseline_tertile": {"by_year": dec_t, "trend": dec_trend},
                       "theil_decomp_eu_cohort": {"by_year": dec_c, "trend": dec_c_trend}}

    # --- 初年率分组轨迹（追赶组 vs 高位组），2008→2024 ---
    traj = {}
    for metric, col in [("fatal", "fatal_rate"), ("nonfatal", "nonfatal_rate")]:
        df = panel[["geo", "year", col]].rename(columns={col: "rate"})
        g = df[df["year"].isin([2008, 2024])].pivot(index="geo", columns="year", values="rate")
        g = g.dropna()
        g.columns = ["r2008", "r2024"]
        g["log_change"] = np.log(g["r2024"] / g["r2008"])
        g = g.merge(groups[["geo", f"{metric}_tertile"]], on="geo", how="left")
        by = {}
        for tn in ["low", "mid", "high"]:
            sub = g[g[f"{metric}_tertile"] == tn]
            if len(sub) == 0:
                continue
            by[tn] = {"n": int(len(sub)),
                      "mean_r2008": round(float(sub["r2008"].mean()), 2),
                      "mean_r2024": round(float(sub["r2024"].mean()), 2),
                      "pct_change": round(float(100 * (sub["r2024"].mean() / sub["r2008"].mean() - 1)), 1),
                      "mean_log_change": round(float(sub["log_change"].mean()), 3)}
        # 横截面 beta（n=28，含端点）
        X = sm.add_constant(np.log(g["r2008"].values))
        m = sm.OLS(g["log_change"].values, X).fit()
        traj[metric] = {
            "n_endpoint_both": int(len(g)),
            "by_baseline_tertile": by,
            "beta_cross_section": {"slope": round(float(m.params[1]), 4),
                                    "se": round(float(m.bse[1]), 4),
                                    "p": round(float(m.pvalues[1]), 4),
                                    "r2": round(float(m.rsquared), 3)},
        }
    out["baseline_tertile_trajectory"] = traj

    # --- 平衡面板（28 国，17 年全有值且无零值）---
    piv = panel.pivot(index="geo", columns="year", values="fatal_rate")
    nf = panel.pivot(index="geo", columns="year", values="nonfatal_rate")
    full_f = set(piv.dropna().index) - set(panel.loc[panel["fatal_rate"] == 0, "geo"])
    full_n = set(nf.dropna().index) - set(panel.loc[panel["nonfatal_rate"] == 0, "geo"])
    bal = sorted(set(piv.dropna().index) & set(nf.dropna().index))
    bp = {}
    for metric, col in [("fatal", "fatal_rate"), ("nonfatal", "nonfatal_rate")]:
        d = panel[panel["geo"].isin(bal)][["geo", "year", col]].rename(columns={col: "rate"})
        cs = cross_section_stats(d, YEARS)
        bp[metric] = {"n_countries": len(bal),
                      "cv_2008": cs["2008"]["cv"], "cv_2024": cs["2024"]["cv"],
                      "theil_2008": cs["2008"]["theil"], "theil_2024": cs["2024"]["theil"],
                      "sd_log_2008": cs["2008"]["sd_log"], "sd_log_2024": cs["2024"]["sd_log"],
                      "cv_trend": ols_trend(sorted(int(y) for y in cs), [cs[str(y)]["cv"] for y in sorted(int(y) for y in cs)]),
                      "sd_log_trend": ols_trend(sorted(int(y) for y in cs), [cs[str(y)]["sd_log"] for y in sorted(int(y) for y in cs)])}
    out["balanced_panel"] = {"countries": bal, "n": len(bal), "indicators": bp}

    # --- 敏感性：剔除 2020 与 2021；剔除零值格；仅 2010–2024 ---
    sens = {}
    for label, drop_years in [("drop2020", [2020]), ("drop2021", [2021]),
                              ("drop2020_2021", [2020, 2021])]:
        s = {}
        for metric, col in [("fatal", "fatal_rate"), ("nonfatal", "nonfatal_rate")]:
            d = panel[~panel["year"].isin(drop_years)][["geo", "year", col]].rename(columns={col: "rate"})
            cs = cross_section_stats(d, [y for y in YEARS if y not in drop_years])
            ys = sorted(int(y) for y in cs)
            s[metric] = {
                "cv_2008": cs["2008"]["cv"], "cv_2024": cs["2024"]["cv"],
                "cv_trend": ols_trend(ys, [cs[str(y)]["cv"] for y in ys]),
                "theil_2008": cs["2008"]["theil"], "theil_2024": cs["2024"]["theil"],
                "theil_trend": ols_trend(ys, [cs[str(y)]["theil"] for y in ys]),
                "sd_log_trend": ols_trend(ys, [cs[str(y)]["sd_log"] for y in ys]),
            }
        sens[label] = s
    # 零值保留（原值 0 参与横截面统计）的敏感性
    inc = {}
    for metric, col in [("fatal", "fatal_rate"), ("nonfatal", "nonfatal_rate")]:
        d = raw_panel[["geo", "year", col]].rename(columns={col: "rate"})
        cs = cross_section_stats(d, YEARS)
        ys = sorted(int(y) for y in cs)
        inc[metric] = {
            "cv_2008": cs["2008"]["cv"], "cv_2024": cs["2024"]["cv"],
            "cv_trend": ols_trend(ys, [cs[str(y)]["cv"] for y in ys]),
            "theil_2008": cs["2008"]["theil"], "theil_2024": cs["2024"]["theil"],
            "theil_trend": ols_trend(ys, [cs[str(y)]["theil"] for y in ys]),
        }
    sens["include_zeros"] = inc
    out["sensitivity"] = sens

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


if __name__ == "__main__":
    res = build()
    print("OK ->", OUT)
    print("balanced n =", res["balanced_panel"]["n"])
    for metric in ["fatal", "nonfatal"]:
        cs = res[metric]["cross_section"]
        print(metric, "CV", cs["2008"]["cv"], "->", cs["2024"]["cv"],
              "| CV trend p", cs["cv_trend"]["p"],
              "| Theil", cs["2008"]["theil"], "->", cs["2024"]["theil"],
              "| Theil trend p", cs["theil_trend"]["p"],
              "| sd_log", cs["2008"]["sd_log"], "->", cs["2024"]["sd_log"],
              "| sd_log p", cs["sd_log_trend"]["p"])
        dt = res[metric]["theil_decomp_baseline_tertile"]["by_year"]
        print("  baseline-tertile decomp 2008:", dt["2008"], "2024:", dt["2024"])
        dc = res[metric]["theil_decomp_eu_cohort"]["by_year"]
        print("  eu-cohort decomp 2008:", dc["2008"], "2024:", dc["2024"])
        print("  baseline-tertile trend between p:", res[metric]["theil_decomp_baseline_tertile"]["trend"]["between"]["p"],
              "within p:", res[metric]["theil_decomp_baseline_tertile"]["trend"]["within"]["p"])
        print("  trajectory:", json.dumps(res["baseline_tertile_trajectory"][metric], ensure_ascii=False))
