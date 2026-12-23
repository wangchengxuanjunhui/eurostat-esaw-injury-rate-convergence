# -*- coding: utf-8 -*-
"""round-005 候选 1 · 阶段 3 v0.2 补充分析 E：就业人数加权敏感性（回应 Gate B P0）。

数据源：Eurostat lfsa_egan2（Employed persons by economic activity (NACE Rev.2)），
  sex=T, age=Y15-64, nace_r2=TOTAL, unit=THS_PER, 31 国 2008–2024。
产出 results_v02_employment.json（不修改原结果）。
"""
import json
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

HERE = Path(__file__).resolve().parent
S2 = HERE.parent / "阶段2-Eurostat事故趋同"
CACHE = HERE / "_cache_lfsa_egan2.json"
OUT = HERE / "results_v02_employment.json"
PANEL = pd.read_csv(S2 / "accident_rates_panel.csv")
YEARS = list(range(2008, 2025))
GEOS = sorted(PANEL["geo"].unique())
METRICS = {"fatal": "fatal_rate", "nonfatal": "nonfatal_rate"}
SEED = 20261223


def fetch():
    params = ["format=JSON", "lang=EN", "sex=T", "age=Y15-64", "nace_r2=TOTAL", "unit=THS_PER"]
    params += [f"geo={g}" for g in GEOS]
    params += [f"time={y}" for y in YEARS]
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/lfsa_egan2?" + "&".join(params)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    raw = urllib.request.urlopen(req, timeout=60).read()
    CACHE.write_bytes(raw)
    return json.loads(raw)


def parse(d):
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
        rows.append({"geo": rec["geo"], "year": int(rec["time"]), "emp": float(v)})
    return pd.DataFrame(rows)


def main():
    d = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else fetch()
    emp = parse(d)
    emp = emp[emp["year"].between(2008, 2024)]
    print("employment rows", len(emp), "countries", emp["geo"].nunique(),
          "years", emp["year"].min(), emp["year"].max())

    panel = PANEL.copy()
    for col in ["fatal_rate", "nonfatal_rate"]:
        panel.loc[panel[col] == 0, col] = np.nan
    panel = panel.merge(emp, on=["geo", "year"], how="left")

    def wmean(x, w):
        return float(np.sum(w * x) / np.sum(w))

    def wcv(x, w):
        mu = wmean(x, w)
        var = float(np.sum(w * (x - mu) ** 2) / np.sum(w))
        return float(np.sqrt(var) / mu)

    def wtheil(x, w):
        x = np.asarray(x, float)
        w = np.asarray(w, float)
        mu = np.sum(w * x) / np.sum(w)
        r = x / mu
        with np.errstate(divide="ignore", invalid="ignore"):
            t = np.where(r > 0, r * np.log(np.where(r > 0, r, 1.0)), 0.0)
        return float(np.sum(w * t) / np.sum(w))

    def wsdlog(x, w):
        x = np.asarray(x, float)
        w = np.asarray(w, float)
        lx = np.log(x)
        mu = np.sum(w * lx) / np.sum(w)
        return float(np.sqrt(np.sum(w * (lx - mu) ** 2) / np.sum(w)))

    def ols_hac(years, vals):
        X = sm.add_constant(np.asarray(years, float))
        m = sm.OLS(np.asarray(vals, float), X).fit()
        mh = m.get_robustcov_results(cov_type="HAC", maxlags=2) if False else sm.OLS(np.asarray(vals, float), X).fit(cov_type="HAC", cov_kwds={"maxlags": 2})
        ci = mh.conf_int()[1]
        return {"slope": round(float(mh.params[1]), 5), "se_hac": round(float(mh.bse[1]), 5),
                "p_hac": round(float(mh.pvalues[1]), 5),
                "ci95_hac": [round(float(ci[0]), 5), round(float(ci[1]), 5)],
                "r2": round(float(m.rsquared), 3), "n_years": int(len(years))}

    out = {"generated": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
           "source": "Eurostat lfsa_egan2 sex=T age=Y15-64 nace_r2=TOTAL unit=THS_PER",
           "coverage": {"n_rows": int(len(emp)), "n_countries": int(emp["geo"].nunique())},
           "weighted": {}, "unweighted_same_rows": {}, "beta_weighted": {}, "country_year_emp": []}

    # 发射/受伤率加权的横截面统计（逐年）
    for metric, col in METRICS.items():
        ys, w_cv, w_th, w_sd, u_cv, u_th, u_sd = [], [], [], [], [], [], []
        for t in YEARS:
            g = panel[(panel["year"] == t)].dropna(subset=[col, "emp"])
            if len(g) < 5:
                continue
            v = g[col].values.astype(float)
            w = g["emp"].values.astype(float)
            ys.append(t)
            w_cv.append(wcv(v, w)); w_th.append(wtheil(v, w)); w_sd.append(wsdlog(v, w))
            u_cv.append(wcv(v, np.ones_like(w))); u_th.append(wtheil(v, np.ones_like(w))); u_sd.append(wsdlog(v, np.ones_like(w)))
        blk = {}
        for name, series in [("cv", w_cv), ("theil", w_th), ("sd_log", w_sd)]:
            r = ols_hac(ys, series)
            r["first"] = round(series[0], 4); r["last"] = round(series[-1], 4)
            r["first_year"] = ys[0]; r["last_year"] = ys[-1]
            blk[name] = r
        out["weighted"][metric] = blk
        out["unweighted_same_rows"][metric] = {
            "cv_first_last": [round(u_cv[0], 4), round(u_cv[-1], 4)],
            "theil_first_last": [round(u_th[0], 4), round(u_th[-1], 4)],
            "sd_log_first_last": [round(u_sd[0], 4), round(u_sd[-1], 4)]}

    # 就业加权 beta（2008→2024，权重=2008 就业人数）
    for metric, col in METRICS.items():
        a = panel[(panel["year"] == 2008) & (panel[col] > 0)].set_index("geo")[[col, "emp"]]
        b = panel[(panel["year"] == 2024) & (panel[col] > 0)].set_index("geo")[[col, "emp"]]
        common = sorted(set(a.index) & set(b.index) & set(a.dropna().index) & set(b.dropna().index))
        x = np.log(a.loc[common, col].astype(float).values)
        y = np.log(b.loc[common, col].astype(float).values) - x
        w = a.loc[common, "emp"].astype(float).values
        w = w / w.mean()
        X = sm.add_constant(x)
        m = sm.WLS(y, X, weights=w).fit()
        # 配对 bootstrap（国家、权重一起重抽）
        rng = np.random.default_rng(SEED)
        bs = []
        for _ in range(2000):
            idx = rng.integers(0, len(common), len(common))
            if len(set(idx)) < 5:
                continue
            try:
                bs.append(float(sm.WLS(y[idx], X[idx], weights=w[idx]).fit().params[1]))
            except Exception:
                pass
        bs = np.asarray(bs)
        out["beta_weighted"][metric] = {
            "n": int(len(common)), "slope": round(float(m.params[1]), 4),
            "se": round(float(m.bse[1]), 4), "p": round(float(m.pvalues[1]), 4),
            "boot_ci95": [round(float(np.percentile(bs, 2.5)), 4), round(float(np.percentile(bs, 97.5)), 4)],
            "countries": common}
        for g, row in a.loc[common].iterrows():
            if g in ["FR", "RO", "BE", "LT"]:
                pass
    emp_rows = panel[["geo", "year", "emp"]].dropna()
    out["country_year_emp"] = emp_rows.to_dict(orient="records")
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("OK ->", OUT)
    for metric in METRICS:
        print(metric, json.dumps(out["weighted"][metric], ensure_ascii=False))
        print(" beta_w", out["beta_weighted"][metric])


if __name__ == "__main__":
    main()
