# -*- coding: utf-8 -*-
"""Make Figures 1-4 for Eurostat ESAW convergence manuscript v0.1.

All plotted values are read from the stage-1/stage-2 outputs and asserted
against the manuscript values. Outputs: figures/Figure1-4.{png,tif}
(600 dpi, TIFF RGB LZW) and figures/figure_sources.json.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from scipy import stats

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
ST1 = BASE / "阶段1-Eurostat事故趋同"
ST2 = BASE / "阶段2-Eurostat事故趋同"
OUT = Path(__file__).parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results.json").read_text(encoding="utf-8"))
s1 = json.loads((ST1 / "feasibility_convergence.json").read_text(encoding="utf-8"))
panel = pd.read_csv(ST2 / "accident_rates_panel.csv")
groups = pd.read_csv(ST2 / "country_groups.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

sources = {"manuscript": "Manuscript_draft_v0.1.md", "generated_by": "make_figures.py"}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


# ------------------------------------------------------------------ Figure 1
fatal1, nonfatal1 = s1["fatal"], s1["nonfatal"]
n_countries = res["sample"]["n_countries"]
y0, y1 = res["sample"]["years"]
n_years = y1 - y0 + 1
assert n_countries == 31 and (y0, y1) == (2008, 2024) and n_years == 17
assert res["sample"]["missing"]["fatal_missing"] == 12
assert res["sample"]["missing"]["nonfatal_missing"] == 12
assert len(res["sample"]["zeros"]["fatal_zero"]) == 4
assert len(res["sample"]["zeros"]["nonfatal_zero"]) == 1
assert fatal1["n_country_years_raw"] == nonfatal1["n_country_years_raw"] == 515
assert fatal1["n_balanced"] == nonfatal1["n_balanced"] == 28
cells = n_countries * n_years
assert cells == 527 and cells - 12 == 515
assert (fatal1["flags_summary"]["b"], nonfatal1["flags_summary"]["b"]) == (44, 42)
assert nonfatal1["flags_summary"]["p"] == 1

fig, ax = plt.subplots(figsize=(9.6, 7.0))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")


def box(x, y, w, h, text, fc="#eef4fb", ec="#2c5aa0", fs=8.2, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.2",
                                linewidth=0.9, edgecolor=ec, facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", linespacing=1.4)


def arrow(x1, y1_, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1_), (x2, y2), arrowstyle="-|>", mutation_scale=10,
                                 linewidth=0.9, color="#333333", shrinkA=0, shrinkB=0))


box(6, 78, 88, 16,
    "Eurostat ESAW occupational injury statistics  |  31 countries, 2008–2024\n"
    "Fatal (hsw_n2_02) and non-fatal (hsw_n2_01) incidence rates per 100,000 workers, NACE Rev. 2 total\n"
    f"Full country-year matrix: 31 countries x 17 years = {cells} cells per indicator",
    fc="#e8f0fb")
box(6, 55, 88, 14,
    f"Published values: {fatal1['n_country_years_raw']} cells per indicator; 12 missing cells in both indicators\n"
    "Croatia 2008–2009; Iceland 2008–2010 and 2024; United Kingdom 2019–2024\n"
    "Break in series (b) flags retained as values: 44 fatal, 42 non-fatal; provisional (p): 1 non-fatal",
    fc="#eaf3ea", ec="#2e7d32", fs=8.0)
box(6, 32, 88, 13,
    "Five zero cells excluded from log-based dispersion measures\n"
    "Fatal: Iceland 2011, 2012, 2013 and 2021   |   Non-fatal: Iceland 2021\n"
    f"Primary cross-sections: 29–31 countries per year (mean, median, CV, Theil, log-SD)",
    fc="#fff6e5", ec="#b26a00", fs=8.0)
box(6, 4, 88, 16,
    "Main cross-sections: 29–31 countries per year, 2008–2024\n"
    "Balanced panel: 28 countries with all 17 annual observations and no zero values\n"
    "Baseline (2008) tertile groups: 29 countries  |  Beta analysis (2008 and 2024 values): 28 countries",
    fc="#e4f2e8", ec="#2e7d32", bold=True, fs=8.2)
arrow(50, 78, 50, 69.3)
arrow(50, 55, 50, 45.3)
arrow(50, 32, 50, 20.3)
ax.text(50, 97.5, "Figure 1. Flow diagram of sample construction", ha="center", va="center",
        fontsize=11.5, fontweight="bold")
save(fig, "Figure1", {
    "sources": ["阶段1-Eurostat事故趋同/feasibility_convergence.json",
                "阶段2-Eurostat事故趋同/results.json"],
    "values": {"n_countries": 31, "years": [2008, 2024], "cells_per_indicator": 527,
               "published_cells_per_indicator": 515, "missing_per_indicator": 12,
               "zero_cells_excluded": 5, "zero_fatal": 4, "zero_nonfatal": 1,
               "balanced_panel_n": 28, "beta_n": 28, "baseline_tertile_n": 29,
               "break_flags": {"fatal": 44, "nonfatal": 42}, "provisional_flags": 1},
})

# ------------------------------------------------------------------ Figure 2
measures = [
    ("cv", "Coefficient of variation (CV)", "cv_trend"),
    ("theil", "Theil index", "theil_trend"),
    ("sd_log", "Log-scale SD", "sd_log_trend"),
]
years = list(range(2008, 2025))
assert len(years) == 17
fig, axes = plt.subplots(2, 3, figsize=(11.0, 6.2))
colours = {"fatal": "#c0504d", "nonfatal": "#4c78a8"}
for i, (ind, label, colour) in enumerate([("fatal", "Fatal injuries", "#c0504d"),
                                          ("nonfatal", "Non-fatal injuries", "#4c78a8")]):
    cs = res[ind]["cross_section"]
    for j, (key, title, tkey) in enumerate(measures):
        ax = axes[i, j]
        vals = np.array([cs[str(y)][key] for y in years], dtype=float)
        tr = cs[tkey]
        # recompute OLS from the annual series and assert agreement with results.json
        lr = stats.linregress(years, vals)
        assert abs(lr.slope - tr["slope"]) < 1e-4, (ind, key, lr.slope, tr["slope"])
        assert abs(lr.stderr - tr["se"]) < 5e-5, (ind, key, lr.stderr, tr["se"])
        assert abs(lr.pvalue - tr["p"]) < 1e-4, (ind, key, lr.pvalue, tr["p"])
        ax.plot(years, vals, color=colour, lw=1.2, marker="o", ms=3.8,
                markerfacecolor="white", markeredgewidth=0.8, zorder=3)
        xs = np.array([2008, 2024], dtype=float)
        ax.plot(xs, lr.intercept + lr.slope * xs, color="#222222", lw=1.4, ls="--", zorder=4)
        p_txt = "p < 0.001" if tr["p"] < 0.001 else f"p = {tr['p']:.3f}"
        ax.text(0.03, 0.97,
                f"2008: {vals[0]:.3f} → 2024: {vals[-1]:.3f}\n"
                f"slope = {tr['slope']:+.5f}/yr ({p_txt}); R² = {tr['r2']:.3f}",
                transform=ax.transAxes, va="top", ha="left", fontsize=7.4,
                bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="0.8", alpha=0.95))
        ax.set_xlim(2007.2, 2024.8)
        ax.set_xticks([2008, 2012, 2016, 2020, 2024])
        lo, hi = vals.min(), vals.max()
        rng = hi - lo
        ax.set_ylim(lo - 0.05 * rng, hi + 0.42 * rng)
        ax.grid(True, color="0.9", lw=0.6)
        if i == 0:
            ax.set_title(title, fontsize=10.0)
        if j == 0:
            ax.set_ylabel(f"{label}\nDispersion measure", fontsize=8.8)
        else:
            ax.set_ylabel("")
fig.suptitle("Figure 2. Annual cross-country dispersion of reported occupational injury rates, 2008–2024",
             fontsize=11.5, fontweight="bold", y=0.99)

# also assert the manuscript endpoint values
assert round(res["fatal"]["cross_section"]["2008"]["cv"], 3) == 0.501
assert round(res["fatal"]["cross_section"]["2024"]["cv"], 3) == 0.481
assert round(res["nonfatal"]["cross_section"]["2008"]["cv"], 3) == 0.661
assert round(res["nonfatal"]["cross_section"]["2024"]["cv"], 3) == 0.720
fig.tight_layout(rect=(0, 0, 1, 0.96))
save(fig, "Figure2", {
    "sources": ["阶段2-Eurostat事故趋同/results.json"],
    "measures": ["cv", "theil", "sd_log"],
    "values": {ind: {"2008": {k: res[ind]["cross_section"]["2008"][k] for k, *_ in measures},
                     "2024": {k: res[ind]["cross_section"]["2024"][k] for k, *_ in measures},
                     "trends": {k: res[ind]["cross_section"][t] for _, k, t in measures}}
               for ind in ("fatal", "nonfatal")},
})

# ------------------------------------------------------------------ Figure 3
fig, axes = plt.subplots(2, 1, figsize=(9.6, 6.6), sharex=True)
for i, (ind, label, tkey) in enumerate([("fatal", "Fatal injuries", "fatal"),
                                        ("nonfatal", "Non-fatal injuries", "nonfatal")]):
    ax = axes[i]
    by = res[ind]["theil_decomp_baseline_tertile"]["by_year"]
    tr = res[ind]["theil_decomp_baseline_tertile"]["trend"]
    ys = [y for y in years if str(y) in by]
    bet = np.array([by[str(y)]["between"] for y in ys])
    wit = np.array([by[str(y)]["within"] for y in ys])
    tot = np.array([by[str(y)]["total"] for y in ys])
    # decomposition sums to total (rounding tolerance)
    assert np.all(np.abs(bet + wit - tot) < 2.5e-4)
    ax.bar(ys, bet, width=0.78, color="#4c78a8", label="Between-group component", zorder=3)
    ax.bar(ys, wit, width=0.78, bottom=bet, color="#f0a202", label="Within-group component",
           zorder=3)
    ax.plot(ys, tot, color="#222222", lw=1.2, marker="o", ms=3.4,
            markerfacecolor="white", markeredgewidth=0.8, zorder=4, label="Total Theil index")
    b0, b1 = by["2008"], by["2024"]
    assert round(b0["between_share_pct"], 1) == (77.3 if ind == "fatal" else 79.1)
    assert round(b1["between_share_pct"], 1) == (19.4 if ind == "fatal" else 50.9)
    p_txt = "p < 0.001" if tr["within"]["p"] < 0.001 else f"p = {tr['within']['p']:.3f}"
    ax.text(0.015, 0.97,
            f"Between-group share: {b0['between_share_pct']:.1f}% (2008) → {b1['between_share_pct']:.1f}% (2024)\n"
            f"Between trend: {tr['between']['slope']:+.5f}/yr (p = {tr['between']['p']:.5f})\n"
            f"Within trend: {tr['within']['slope']:+.5f}/yr ({p_txt})",
            transform=ax.transAxes, va="top", ha="left", fontsize=7.6,
            bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="0.8", alpha=0.95))
    ax.set_ylabel(f"{label}\nTheil index", fontsize=8.8)
    ax.set_ylim(0, max(tot) * 1.36)
    ax.set_xlim(2007.2, 2024.8)
    ax.set_xticks(years[::2])
    ax.grid(True, axis="y", color="0.9", lw=0.6)
    ax.legend(loc="upper right", fontsize=7.6, frameon=True, framealpha=0.95)
axes[1].set_xlabel("Year")
fig.suptitle("Figure 3. Stacked Theil decomposition by baseline (2008) rate tertile, 2008–2024",
             fontsize=11.5, fontweight="bold", y=0.99)
fig.tight_layout(rect=(0, 0, 1, 0.96))
save(fig, "Figure3", {
    "sources": ["阶段2-Eurostat事故趋同/results.json"],
    "values": {ind: {"2008": res[ind]["theil_decomp_baseline_tertile"]["by_year"]["2008"],
                     "2024": res[ind]["theil_decomp_baseline_tertile"]["by_year"]["2024"],
                     "trend": res[ind]["theil_decomp_baseline_tertile"]["trend"],
                     "n_years": len([y for y in years if str(y) in res[ind]["theil_decomp_baseline_tertile"]["by_year"]])}
               for ind in ("fatal", "nonfatal")},
})

# ------------------------------------------------------------------ Figure 4
fig, axes = plt.subplots(2, 2, figsize=(11.0, 8.6))
tert_order = ["low", "mid", "high"]
tert_label = {"low": "Low", "mid": "Middle", "high": "High"}
tert_col = {"low": "#2c7fb8", "mid": "#f0a202", "high": "#c0504d"}

traj = res["baseline_tertile_trajectory"]
for k, (ind, label, col) in enumerate([("fatal", "Fatal injuries", "fatal"),
                                        ("nonfatal", "Non-fatal injuries", "nonfatal")]):
    # ---- top row: mean rate by baseline tertile in 2008 and 2024
    ax = axes[0, k]
    tra = traj[ind]["by_baseline_tertile"]
    means08 = [tra[t]["mean_r2008"] for t in tert_order]
    means24 = [tra[t]["mean_r2024"] for t in tert_order]
    pcts = [tra[t]["pct_change"] for t in tert_order]
    x = np.arange(3)
    w = 0.36
    ax.bar(x - w / 2, means08, width=w, color="#9ecae1", edgecolor="#2c5aa0", linewidth=0.6,
           label="2008")
    ax.bar(x + w / 2, means24, width=w, color=tert_col["high"] if ind == "fatal" else "#2171b5",
           edgecolor="#222222", linewidth=0.5, label="2024")
    for xi, m8, m24, pc in zip(x, means08, means24, pcts):
        fmt = "{:.2f}" if ind == "fatal" else "{:,.0f}"
        ax.text(xi - w / 2, m8 * 1.01, fmt.format(m8), ha="center", va="bottom", fontsize=6.8, color="0.25")
        ax.text(xi + w / 2, m24 * 1.01, fmt.format(m24), ha="center", va="bottom", fontsize=6.8, color="0.25")
        # percentage change printed inside the 2024 bar to avoid label collisions
        ax.text(xi + w / 2, m24 * 0.86, f"{pc:.1f}%", ha="center", va="center",
                fontsize=7.0, fontweight="bold", color="white", zorder=5)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{tert_label[t]}\n(n = {tra[t]['n']})" for t in tert_order], fontsize=8.5)
    ax.set_ylabel("Mean rate per 100,000 workers", fontsize=9.0)
    ax.set_title(f"({'A' if ind == 'fatal' else 'B'}) {label}: mean rate by baseline tertile", fontsize=9.6)
    ax.set_ylim(0, max(means08) * 1.22)
    ax.grid(True, axis="y", color="0.9", lw=0.6)
    ax.legend(loc="upper right", fontsize=7.8, frameon=True)

    # ---- bottom row: beta scatter (2008 log rate vs log change, n = 28)
    ax = axes[1, k]
    colname = "fatal_rate" if ind == "fatal" else "nonfatal_rate"
    tcol = "fatal_tertile" if ind == "fatal" else "nonfatal_tertile"
    a = panel[panel["year"] == 2008].set_index("geo")[colname]
    b = panel[panel["year"] == 2024].set_index("geo")[colname]
    d = pd.concat([a.rename("r08"), b.rename("r24")], axis=1).dropna()
    d = d[(d["r08"] > 0) & (d["r24"] > 0)].copy()
    d["l08"] = np.log(d["r08"])
    d["lchg"] = np.log(d["r24"]) - np.log(d["r08"])
    d = d.join(groups.set_index("geo")[[tcol]])
    assert len(d) == 28, (ind, len(d))
    lr = stats.linregress(d["l08"], d["lchg"])
    bc = traj[ind]["beta_cross_section"]
    assert abs(lr.slope - bc["slope"]) < 1e-4, (ind, lr.slope, bc["slope"])
    assert abs(lr.stderr - bc["se"]) < 5e-5, (ind, lr.stderr, bc["se"])
    assert abs(lr.pvalue - bc["p"]) < 1e-4, (ind, lr.pvalue, bc["p"])
    assert abs(lr.rvalue ** 2 - bc["r2"]) < 5e-4, (ind, lr.rvalue ** 2, bc["r2"])
    for t in tert_order:
        dt = d[d[tcol] == t]
        ax.scatter(dt["l08"], dt["lchg"], s=42, color=tert_col[t], edgecolor="white",
                   linewidth=0.6, alpha=0.95, zorder=3,
                   label=f"{tert_label[t]} baseline tertile (n = {len(dt)})")
    xs = np.linspace(d["l08"].min() - 0.08, d["l08"].max() + 0.08, 200)
    ax.plot(xs, lr.intercept + lr.slope * xs, color="#222222", lw=1.4, ls="--", zorder=2,
            label="Beta regression line")
    ax.axhline(0, color="0.6", lw=0.8, ls=":", zorder=1)
    p_txt = "p = 0.098" if ind == "fatal" else "p = 0.043"
    assert (round(bc["p"], 3) == 0.098) if ind == "fatal" else (round(bc["p"], 3) == 0.043)
    ax.text(0.02, 0.03,
            f"β = {lr.slope:.3f} (SE {lr.stderr:.3f}); {p_txt}; R² = {lr.rvalue ** 2:.3f}; n = 28",
            transform=ax.transAxes, va="bottom", ha="left", fontsize=7.8,
            bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="0.8", alpha=0.95))
    ylo, yhi = d["lchg"].min(), d["lchg"].max()
    yrng = yhi - ylo
    ax.set_ylim(ylo - 0.42 * yrng, yhi + 0.10 * yrng)
    # annotation for the country named in the manuscript
    ann = "FR" if ind == "fatal" else "LV"
    if ann in d.index:
        row = d.loc[ann]
        ax.annotate(ann, xy=(row["l08"], row["lchg"]), xytext=(6, 4),
                    textcoords="offset points", fontsize=7.6, color="0.15")
    ax.set_xlabel("Log 2008 rate (ln per 100,000 workers)", fontsize=9.0)
    ax.set_ylabel("Change in log rate, 2008 → 2024", fontsize=9.0)
    ax.set_title(f"({'C' if ind == 'fatal' else 'D'}) {label}: beta convergence (n = 28 countries)",
                 fontsize=9.6)
    ax.grid(True, color="0.92", lw=0.6)
    ax.legend(loc="upper right", fontsize=7.2, frameon=True, framealpha=0.95)

assert round(traj["fatal"]["beta_cross_section"]["slope"], 3) == -0.308
assert round(traj["nonfatal"]["beta_cross_section"]["slope"], 3) == -0.184
assert [traj["fatal"]["by_baseline_tertile"][t]["pct_change"] for t in tert_order] == [-26.6, -49.4, -56.9]
assert [traj["nonfatal"]["by_baseline_tertile"][t]["pct_change"] for t in tert_order] == [-14.4, -41.8, -43.2]

fig.suptitle("Figure 4. Baseline tertile trajectories and beta convergence, 2008–2024",
             fontsize=11.8, fontweight="bold", y=0.995)
fig.tight_layout(rect=(0, 0, 1, 0.975))
save(fig, "Figure4", {
    "sources": ["阶段2-Eurostat事故趋同/results.json",
                "阶段2-Eurostat事故趋同/accident_rates_panel.csv",
                "阶段2-Eurostat事故趋同/country_groups.csv"],
    "values": {
        ind: {"tertiles": traj[ind]["by_baseline_tertile"],
              "beta": traj[ind]["beta_cross_section"],
              "n_beta": 28}
        for ind in ("fatal", "nonfatal")},
})

(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")
print("WROTE", OUT / "figure_sources.json")
