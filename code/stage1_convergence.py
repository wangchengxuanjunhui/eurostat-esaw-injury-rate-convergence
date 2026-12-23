# -*- coding: utf-8 -*-
"""round-005 候选 1 · 阶段 1 可行性：Eurostat ESAW 欧洲工作事故发生率跨国趋同（2008–2024）。

只读 Eurostat dissemination API（JSON-stat 2.0），原始响应缓存到 _cache/，
结果写 feasibility_convergence.json。要点：
1) hsw_n2_02 致死事故发生率（RT_INC, NACE TOTAL）与 hsw_n2_01 非致死事故发生率
   （RT_INC, NACE TOTAL, sex=T），2008–2024，31 个两字母国别码（剔除 EU 汇总码）。
2) 覆盖与异常：逐年国家数、零值单元格清单、缺失清单。
3) sigma 趋同初值：逐年 CV、Theil 指数、极值比及线性趋势。
4) beta 趋同初值：初年率对后续对数变化的横截面回归 + 面板双向 FE（年+国）敏感性。
"""
import json
import math
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "feasibility_convergence.json"
YEARS = [str(y) for y in range(2008, 2025)]


def get_jsonstat(ds, params, fname):
    p = {"format": "JSON", "lang": "EN"}
    p.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        ds, urllib.parse.urlencode(p, doseq=True))
    CACHE.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE / fname
    if cache_file.exists() and cache_file.stat().st_size > 0:
        raw = cache_file.read_bytes()
    else:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=90) as r:
            raw = r.read()
        cache_file.write_bytes(raw)
    return json.loads(raw.decode("utf-8")), url


def unpack(d):
    ids = d["id"]
    sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((rec, float(v)))
    return rows


def panel_from(ds, extra, fname):
    d, url = get_jsonstat(ds, dict({"time": YEARS}, **extra), fname)
    rows = unpack(d)
    st = d.get("status", {})
    recs = []
    for rec, v in rows:
        g = rec["geo"]
        if len(g) == 2 and g.isalpha():
            recs.append({"geo": g, "year": int(rec["time"]), "rate": v})
    # 把 JSON-stat status 的观察值序号映射回 (geo, year) 对应的 flag
    ids, sizes = d["id"], d["size"]
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        idx = d["dimension"][dim]["category"]["index"]
        rev[dim] = {i: n for n, i in idx.items()}
    flag_map = {}
    for k, f in st.items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        g = rec["geo"]
        if len(g) == 2 and g.isalpha():
            flag_map[(g, int(rec["time"]))] = f
    for r in recs:
        r["flag"] = flag_map.get((r["geo"], r["year"]), "")
    return pd.DataFrame(recs), d.get("updated"), url


def ols_trend(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    X = sm.add_constant(x)
    m = sm.OLS(y, X).fit()
    return {"slope": round(float(m.params[1]), 4), "se": round(float(m.bse[1]), 4),
            "p": round(float(m.pvalues[1]), 4), "r2": round(float(m.rsquared), 3), "n": int(len(x))}


def sigma_stats(df):
    by_year = {}
    for t, g in df.groupby("year"):
        v = g["rate"].values
        n = len(v)
        mean = float(v.mean())
        sd = float(v.std(ddof=0))
        ratios = v / mean
        theil = float(np.mean(np.where(ratios > 0, ratios * np.log(np.where(ratios > 0, ratios, 1)), 0)))
        by_year[str(int(t))] = {
            "n": n, "mean": round(mean, 3), "median": round(float(np.median(v)), 3),
            "sd": round(sd, 3), "cv": round(sd / mean, 3) if mean else None,
            "theil": round(theil, 3),
            "p10_p90": [round(float(np.percentile(v, 10)), 2), round(float(np.percentile(v, 90)), 2)],
            "min": round(float(v.min()), 3), "max": round(float(v.max()), 3),
        }
    ys = sorted(int(k) for k in by_year)
    cvs = [by_year[str(y)]["cv"] for y in ys]
    theils = [by_year[str(y)]["theil"] for y in ys]
    means = [by_year[str(y)]["mean"] for y in ys]
    return {
        "by_year": by_year,
        "cv_trend": ols_trend(ys, cvs),
        "theil_trend": ols_trend(ys, theils),
        "mean_trend": ols_trend(ys, means),
        "cv_first_last": [cvs[0], cvs[-1]],
        "theil_first_last": [theils[0], theils[-1]],
        "mean_first_last": [means[0], means[-1]],
    }


def beta_cross_section(df, y0=2008, y1=2024, label=""):
    a = df[df["year"] == y0].set_index("geo")["rate"]
    b = df[df["year"] == y1].set_index("geo")["rate"]
    common = sorted(set(a.index) & set(b.index))
    common = [g for g in common if a[g] > 0 and b[g] > 0]
    if len(common) < 5:
        return {"label": label, "n": len(common), "error": "too few"}
    x = np.log(a[common].astype(float).values)
    ychg = np.log(b[common].astype(float).values) - x
    X = sm.add_constant(x)
    m = sm.OLS(ychg, X).fit()
    return {
        "label": label, "y0": y0, "y1": y1, "n": len(common),
        "slope_log_initial": round(float(m.params[1]), 4), "se": round(float(m.bse[1]), 4),
        "p": round(float(m.pvalues[1]), 4), "r2": round(float(m.rsquared), 3),
        "annualized_slope": round(float(m.params[1]) / (y1 - y0), 4),
    }


def beta_panel(df, label=""):
    d = df.sort_values(["geo", "year"]).copy()
    d["lrate"] = np.log(d["rate"].where(d["rate"] > 0))
    d["lag"] = d.groupby("geo")["lrate"].shift(1)
    d["dl"] = d["lrate"] - d["lag"]
    d = d.dropna(subset=["dl", "lag"])
    if len(d) < 30:
        return {"label": label, "n": int(len(d)), "error": "too few"}
    m = smf.ols("dl ~ lag + C(year)", data=d).fit(cov_type="cluster", cov_kwds={"groups": d["geo"]})
    return {
        "label": label, "n": int(len(d)), "n_countries": int(d["geo"].nunique()),
        "slope": round(float(m.params["lag"]), 4), "se": round(float(m.bse["lag"]), 4),
        "p": round(float(m.pvalues["lag"]), 4),
        "note": "OLS of annual log change on lagged log rate with year fixed effects; country-clustered SE",
    }


def main():
    res = {"fetched": "2026-12-23", "source": "Eurostat dissemination API (JSON-stat 2.0)"}
    fatal, upd_f, url_f = panel_from("hsw_n2_02", {"unit": "RT_INC", "nace_r2": "TOTAL"}, "hsw_n2_02_RT_INC_TOTAL.json")
    nonf, upd_n, url_n = panel_from("hsw_n2_01", {"unit": "RT_INC", "nace_r2": "TOTAL", "sex": "T"}, "hsw_n2_01_RT_INC_TOTAL_T.json")
    res["datasets"] = {
        "fatal": {"code": "hsw_n2_02", "url": url_f, "updated": upd_f},
        "nonfatal": {"code": "hsw_n2_01", "url": url_n, "updated": upd_n},
    }
    res["flag_legend"] = {
        "b": "break in time series (Eurostat standard flag)",
        "p": "provisional",
    }

    out = {}
    for name, df in (("fatal", fatal), ("nonfatal", nonf)):
        zeros = df[df["rate"] == 0].sort_values(["geo", "year"])
        years_all = sorted(df["year"].unique())
        countries = sorted(df["geo"].unique())
        coverage = {str(int(t)): int((df["year"] == t).sum()) for t in years_all}
        # 平衡面板：17 年全有且无零值
        full = df.groupby("geo").agg(n=("rate", "size"), zeros=("rate", lambda s: int((s == 0).sum())))
        balanced = sorted(full[(full["n"] == len(YEARS)) & (full["zeros"] == 0)].index)
        # 主分析样本：剔除零值单元格（零值多为国家当年未报/口径异常，保留作敏感性）
        clean = df[df["rate"] > 0].copy()
        blk = {
            "n_country_years_raw": int(len(df)),
            "n_countries": len(countries),
            "countries": countries,
            "coverage_by_year": coverage,
            "zeros": [{"geo": r.geo, "year": int(r.year)} for r in zeros.itertuples()],
            "n_zero_cells": int(len(zeros)),
            "zero_countries": sorted(zeros["geo"].unique().tolist()),
            "balanced_countries_n17_nozero": balanced,
            "n_balanced": len(balanced),
            "missing_country_years": int(len(YEARS) * len(countries) - len(df)),
            "flags_summary": {f: int(n) for f, n in df["flag"].replace("", np.nan).dropna().value_counts().items()},
            "flagged_cells": [{"geo": r.geo, "year": int(r.year), "flag": r.flag}
                             for r in df[df["flag"] != ""].sort_values(["geo", "year"]).itertuples()],
        }
        blk["sigma"] = sigma_stats(clean)
        blk["sigma_sensitivity"] = {
            "balanced": sigma_stats(clean[clean["geo"].isin(balanced)]),
            "exclude_2021": sigma_stats(clean[clean["year"] != 2021]),
            "exclude_2020": sigma_stats(clean[clean["year"] != 2020]),
        }
        blk["beta_cross_section"] = {
            "main_2008_2024": beta_cross_section(clean, 2008, 2024, "clean 2008-2024"),
            "balanced_2008_2024": beta_cross_section(clean[clean["geo"].isin(balanced)], 2008, 2024, "balanced 2008-2024"),
            "latest_window_2015_2024": beta_cross_section(clean, 2015, 2024, "clean 2015-2024"),
        }
        blk["beta_panel"] = {
            "main": beta_panel(clean, "clean"),
            "balanced": beta_panel(clean[clean["geo"].isin(balanced)], "balanced"),
        }
        out[name] = blk

    res["fatal"] = out["fatal"]
    res["nonfatal"] = out["nonfatal"]
    res["comparison"] = {
        "fatal_n_country_years": out["fatal"]["n_country_years_raw"],
        "nonfatal_n_country_years": out["nonfatal"]["n_country_years_raw"],
        "both_countries": sorted(set(out["fatal"]["countries"]) & set(out["nonfatal"]["countries"])),
        "fatal_countries_only": sorted(set(out["fatal"]["countries"]) - set(out["nonfatal"]["countries"])),
        "nonfatal_countries_only": sorted(set(out["nonfatal"]["countries"]) - set(out["fatal"]["countries"])),
    }
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("saved", OUT)
    for name in ("fatal", "nonfatal"):
        b = res[name]
        s = b["sigma"]
        print("==", name, "countries", b["n_countries"], "cells", b["n_country_years_raw"], "zeros", b["n_zero_cells"])
        print("   CV 2008/2024:", s["cv_first_last"], "trend:", s["cv_trend"])
        print("   Theil 2008/2024:", s["theil_first_last"], "trend:", s["theil_trend"])
        print("   mean 2008/2024:", s["mean_first_last"])
        print("   beta xs:", b["beta_cross_section"]["main_2008_2024"])
        print("   beta panel:", b["beta_panel"]["main"])


if __name__ == "__main__":
    main()
