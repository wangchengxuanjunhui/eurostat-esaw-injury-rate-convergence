# -*- coding: utf-8 -*-
"""Validate key numbers and citation order in Manuscript_draft_v0.3.md against
stage-2 results.json, results_v02_supplement.json and results_v02_employment.json."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
RES = json.loads((BASE.parent / "阶段2-Eurostat事故趋同" / "results.json").read_text(encoding="utf-8"))
SUP = json.loads((BASE / "results_v02_supplement.json").read_text(encoding="utf-8"))
EMP = json.loads((BASE / "results_v02_employment.json").read_text(encoding="utf-8"))
TXT = (BASE / "Manuscript_draft_v0.3.md").read_text(encoding="utf-8")

fails = []


def close(a, b, tol=0.01):
    return abs(float(a) - float(b)) <= tol


def chk(name, src, stated, tol):
    if not close(src, stated, tol):
        fails.append(f"{name}: src={src} vs draft={stated}")


# --- Abstract word count (<= 200) ---
m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Key words", TXT, re.S)
abstract = m.group(1)
n_words = len(abstract.split())
print("abstract words:", n_words)
if n_words > 200:
    fails.append(f"abstract too long: {n_words}")

# --- Stage-2 core levels ---
core = [
    ("fatal mean 2008", RES["fatal"]["cross_section"]["2008"]["mean"], 3.17, 0.01),
    ("fatal mean 2024", RES["fatal"]["cross_section"]["2024"]["mean"], 1.69, 0.01),
    ("fatal median 2008", RES["fatal"]["cross_section"]["2008"]["median"], 3.29, 0.01),
    ("fatal median 2024", RES["fatal"]["cross_section"]["2024"]["median"], 1.39, 0.01),
    ("nonfatal mean 2008", RES["nonfatal"]["cross_section"]["2008"]["mean"], 1682.13, 0.01),
    ("nonfatal mean 2024", RES["nonfatal"]["cross_section"]["2024"]["mean"], 1008.59, 0.01),
    ("nonfatal median 2008", RES["nonfatal"]["cross_section"]["2008"]["median"], 1988.57, 0.01),
    ("nonfatal median 2024", RES["nonfatal"]["cross_section"]["2024"]["median"], 826.76, 0.01),
    ("fatal theil 2008", RES["fatal"]["cross_section"]["2008"]["theil"], 0.1216, 0.0001),
    ("fatal theil 2024", RES["fatal"]["cross_section"]["2024"]["theil"], 0.1156, 0.0001),
    ("fatal sdlog 2008", RES["fatal"]["cross_section"]["2008"]["sd_log"], 0.5477, 0.0001),
    ("fatal sdlog 2024", RES["fatal"]["cross_section"]["2024"]["sd_log"], 0.5345, 0.0001),
    ("nonfatal theil 2008", RES["nonfatal"]["cross_section"]["2008"]["theil"], 0.2431, 0.0001),
    ("nonfatal theil 2024", RES["nonfatal"]["cross_section"]["2024"]["theil"], 0.2653, 0.0001),
    ("nonfatal sdlog 2008", RES["nonfatal"]["cross_section"]["2008"]["sd_log"], 1.0392, 0.0001),
    ("nonfatal sdlog 2024", RES["nonfatal"]["cross_section"]["2024"]["sd_log"], 0.9656, 0.0001),
    ("fatal CV 2008", RES["fatal"]["cross_section"]["2008"]["cv"], 0.501, 0.001),
    ("fatal CV 2024", RES["fatal"]["cross_section"]["2024"]["cv"], 0.481, 0.001),
    ("nonfatal CV 2008", RES["nonfatal"]["cross_section"]["2008"]["cv"], 0.661, 0.001),
    ("nonfatal CV 2024", RES["nonfatal"]["cross_section"]["2024"]["cv"], 0.720, 0.001),
]
for name, src, stated, tol in core:
    chk(name, src, stated, tol)

# --- Stage-2 tertile decomposition (Panel B full cross-section) ---
for ind, yr, field, stated in [
    ("fatal", "2008", "total", 0.1216), ("fatal", "2008", "between", 0.0940),
    ("fatal", "2008", "within", 0.0276), ("fatal", "2008", "between_share_pct", 77.3),
    ("fatal", "2024", "total", 0.1158), ("fatal", "2024", "between", 0.0225),
    ("fatal", "2024", "within", 0.0933), ("fatal", "2024", "between_share_pct", 19.4),
    ("nonfatal", "2008", "total", 0.2431), ("nonfatal", "2008", "between", 0.1924),
    ("nonfatal", "2008", "within", 0.0507), ("nonfatal", "2008", "between_share_pct", 79.1),
    ("nonfatal", "2024", "total", 0.2628), ("nonfatal", "2024", "between", 0.1338),
    ("nonfatal", "2024", "within", 0.1290), ("nonfatal", "2024", "between_share_pct", 50.9),
]:
    src = RES[ind]["theil_decomp_baseline_tertile"]["by_year"][yr][field]
    chk(f"theilB {ind} {yr} {field}", src, stated, 0.05 if field == "between_share_pct" else 0.0002)

# --- Stage-2 EU cohort (Panel C) ---
for ind, yr, field, stated in [
    ("fatal", "2008", "total", 0.1216), ("fatal", "2008", "between", 0.0412),
    ("fatal", "2008", "within", 0.0804), ("fatal", "2008", "between_share_pct", 33.9),
    ("fatal", "2024", "total", 0.1156), ("fatal", "2024", "between", 0.0158),
    ("fatal", "2024", "within", 0.0999), ("fatal", "2024", "between_share_pct", 13.7),
    ("nonfatal", "2008", "total", 0.2431), ("nonfatal", "2008", "between", 0.0873),
    ("nonfatal", "2008", "within", 0.1558), ("nonfatal", "2008", "between_share_pct", 35.9),
    ("nonfatal", "2024", "total", 0.2653), ("nonfatal", "2024", "between", 0.1162),
    ("nonfatal", "2024", "within", 0.1491), ("nonfatal", "2024", "between_share_pct", 43.8),
]:
    src = RES[ind]["theil_decomp_eu_cohort"]["by_year"][yr][field]
    chk(f"theilC {ind} {yr} {field}", src, stated, 0.05 if field == "between_share_pct" else 0.0002)
chk("eu fatal between trend p", RES["fatal"]["theil_decomp_eu_cohort"]["trend"]["between"]["p"], 0.041, 0.0015)
chk("eu nonfatal between trend p", RES["nonfatal"]["theil_decomp_eu_cohort"]["trend"]["between"]["p"], 0.008, 0.0015)

# --- Supplement A: dispersion trend inference ---
A = SUP["A_dispersion_trend_inference"]
a_checks = [
    ("fatal", "cv", -0.00019, 0.00138, 0.893, 0.859, -0.00228, 0.00191, -0.00774, 0.00762, 0.979),
    ("fatal", "theil", 0.00002, 0.00066, 0.980, 0.976, -0.00107, 0.00111, -0.00381, 0.00355, 0.945),
    ("fatal", "sd_log", 0.00036, 0.00207, 0.863, 0.842, -0.00322, 0.00395, -0.01157, 0.01064, 0.905),
    ("nonfatal", "cv", 0.00709, 0.00144, 0.0002, 0.0, 0.00436, 0.00983, -0.00172, 0.01488, 0.112),
    ("nonfatal", "theil", 0.00282, 0.00077, 0.0023, 0.0, 0.00142, 0.00423, -0.00257, 0.00757, 0.314),
    ("nonfatal", "sd_log", -0.00474, 0.00201, 0.032, 0.052, -0.00953, 0.00005, -0.01530, 0.00908, 0.447),
]
for ind, mea, slope, se, pols, phac, h1, h2, b1, b2, bp in a_checks:
    x = A[ind][mea]
    chk(f"A {ind} {mea} slope", x["slope"], slope, 1e-5)
    chk(f"A {ind} {mea} se_ols", x["se_ols"], se, 1e-5)
    chk(f"A {ind} {mea} p_ols", x["p_ols"], pols, 0.0015)
    chk(f"A {ind} {mea} p_hac", x["p_hac"], phac if phac > 0 else x["p_hac"], 0.0015 if phac > 0 else 1e-9)
    if phac == 0.0:
        if x["p_hac"] > 0.001:
            fails.append(f"A {ind} {mea} p_hac not <0.001: {x['p_hac']}")
    chk(f"A {ind} {mea} ci_hac lo", x["ci95_hac"][0], h1, 1e-5)
    chk(f"A {ind} {mea} ci_hac hi", x["ci95_hac"][1], h2, 1e-5)
    chk(f"A {ind} {mea} ci_boot lo", x["ci95_boot"][0], b1, 1e-5)
    chk(f"A {ind} {mea} ci_boot hi", x["ci95_boot"][1], b2, 1e-5)
    chk(f"A {ind} {mea} boot p", x["boot_p_two_sided"], bp, 0.0015)

# --- Supplement A tertile decomposition trends (HAC) ---
for ind, field, slope, phac in [
    ("fatal", "between", -0.00343, 0.0), ("fatal", "within", 0.00310, 0.0), ("fatal", "total", -0.00034, 0.550),
    ("nonfatal", "between", -0.00284, 0.0), ("nonfatal", "within", 0.00561, 0.0), ("nonfatal", "total", 0.00277, 0.00022),
]:
    t = A[f"{ind}_tertile_decomp"]["trend"][field]
    chk(f"Atrend {ind} {field} slope", t["slope"], slope, 0.00002)
    if phac == 0.0:
        if t["p_hac"] > 0.001:
            fails.append(f"Atrend {ind} {field} p_hac not <0.001: {t['p_hac']}")
    else:
        chk(f"Atrend {ind} {field} p_hac", t["p_hac"], phac, 0.0015)

# --- Supplement B: fixed 28-country decomposition ---
B = SUP["B_fixed_sample_theil_decomp"]
for ind in ("fatal", "nonfatal"):
    b = B[ind]
    for yr, tot, bet, wit, sh in [
        ("2008", 0.1038 if ind == "fatal" else 0.2429, 0.0831 if ind == "fatal" else 0.1969, 0.0208 if ind == "fatal" else 0.0460, 80.0 if ind == "fatal" else 81.0),
        ("2024", 0.1158 if ind == "fatal" else 0.2628, 0.0242 if ind == "fatal" else 0.1354, 0.0916 if ind == "fatal" else 0.1274, 20.9 if ind == "fatal" else 51.5),
    ]:
        x = b[yr]
        chk(f"B {ind} {yr} total", x["total"], tot, 0.0002)
        chk(f"B {ind} {yr} between", x["between"], bet, 0.0002)
        chk(f"B {ind} {yr} within", x["within"], wit, 0.0002)
        chk(f"B {ind} {yr} share", x["between_share_pct"], sh, 0.05)
        chk(f"B {ind} {yr} n", x["n"], 28, 0)
    for field, slope, phac in [
        ("between", -0.00254 if ind == "fatal" else -0.00303, 0.0),
        ("within", 0.00339 if ind == "fatal" else 0.00560, 0.0),
        ("total", 0.00086 if ind == "fatal" else 0.00257, 0.164 if ind == "fatal" else 0.00061),
    ]:
        t = b["trend"][field]
        chk(f"B {ind} {field} slope", t["slope"], slope, 0.00002)
        if phac == 0.0:
            if t["p_hac"] > 0.001:
                fails.append(f"B {ind} {field} p_hac not <0.001: {t['p_hac']}")
        else:
            chk(f"B {ind} {field} p_hac", t["p_hac"], phac, 0.0015)
        if ind == "fatal" and field == "between":
            chk("B fatal between ci lo", t["ci95_hac"][0], -0.00329, 1e-5)
            chk("B fatal between ci hi", t["ci95_hac"][1], -0.00178, 1e-5)
        if ind == "nonfatal" and field == "between":
            chk("B nonfatal between ci lo", t["ci95_hac"][0], -0.00425, 1e-5)
            chk("B nonfatal between ci hi", t["ci95_hac"][1], -0.00181, 1e-5)
        if ind == "nonfatal" and field == "within":
            chk("B nonfatal within ci lo", t["ci95_hac"][0], 0.00391, 1e-5)
            chk("B nonfatal within ci hi", t["ci95_hac"][1], 0.00730, 1e-5)
        if ind == "nonfatal" and field == "total":
            chk("B nonfatal total ci lo", t["ci95_hac"][0], 0.00110, 1e-5)
            chk("B nonfatal total ci hi", t["ci95_hac"][1], 0.00404, 1e-5)

# --- Supplement C: break-flag sensitivity ---
C = SUP["C_break_flag_sensitivity"]
c_checks = [
    ("fatal", "cv", 0.499), ("fatal", "theil", 0.524), ("fatal", "sd_log", 0.743),
    ("nonfatal", "cv", 0.0), ("nonfatal", "theil", 0.002), ("nonfatal", "sd_log", 0.130),
]
for ind, mea, p in c_checks:
    x = C[ind]["measures"][mea]
    if p == 0.0:
        if x["p_hac"] > 0.001:
            fails.append(f"C {ind} {mea} p_hac not <0.001: {x['p_hac']}")
    else:
        chk(f"C {ind} {mea} p_hac", x["p_hac"], p, 0.0015)
chk("C fatal removed", C["fatal"]["n_obs_removed"], 44, 0)
chk("C nonfatal removed", C["nonfatal"]["n_obs_removed"], 43, 0)
chk("C fatal years", len(C["fatal"]["years_used"]), 16, 0)
ex = C["fatal"]["exclude_flags_except_2020"]
chk("C ex2020 fatal cv", ex["cv"]["p_hac"], 0.552, 0.0015)
chk("C ex2020 fatal theil", ex["theil"]["p_hac"], 0.529, 0.0015)
chk("C ex2020 fatal sdlog", ex["sd_log"]["p_hac"], 0.597, 0.0015)
exn = C["nonfatal"]["exclude_flags_except_2020"]
if exn["cv"]["p_hac"] > 0.001:
    fails.append("C ex2020 nonfatal cv not <0.001")
chk("C ex2020 nonfatal theil", exn["theil"]["p_hac"], 0.001, 0.0005)
chk("C ex2020 nonfatal sdlog", exn["sd_log"]["p_hac"], 0.155, 0.0015)

# --- Supplement D: beta influence ---
D = SUP["D_beta_influence"]
chk("D fatal slope", D["fatal"]["slope"], -0.3077, 0.001)
chk("D fatal se", D["fatal"]["se_ols"], 0.179, 0.001)
chk("D fatal p", D["fatal"]["p_ols"], 0.098, 0.0015)
chk("D fatal boot lo", D["fatal"]["boot_ci95"][0], -0.777, 0.001)
chk("D fatal boot hi", D["fatal"]["boot_ci95"][1], 0.119, 0.001)
chk("D fatal boot p", D["fatal"]["boot_p_two_sided"], 0.165, 0.0015)
chk("D fatal loo min", D["fatal"]["loo_slope_min"], -0.440, 0.001)
chk("D fatal loo max", D["fatal"]["loo_slope_max"], -0.149, 0.001)
chk("D fatal exFR slope", D["fatal"]["slope_excluding_FR"], -0.149, 0.001)
chk("D fatal exFR se", D["fatal"]["se_excluding_FR"], 0.146, 0.001)
chk("D fatal exFR p", D["fatal"]["p_excluding_FR"], 0.316, 0.0015)
chk("D nonfatal slope", D["nonfatal"]["slope"], -0.1839, 0.001)
chk("D nonfatal se", D["nonfatal"]["se_ols"], 0.086, 0.001)
chk("D nonfatal p", D["nonfatal"]["p_ols"], 0.043, 0.0015)
chk("D nonfatal boot lo", D["nonfatal"]["boot_ci95"][0], -0.310, 0.001)
chk("D nonfatal boot hi", D["nonfatal"]["boot_ci95"][1], -0.051, 0.001)
chk("D nonfatal boot p", D["nonfatal"]["boot_p_two_sided"], 0.026, 0.0015)
chk("D nonfatal loo min", D["nonfatal"]["loo_slope_min"], -0.200, 0.001)
chk("D nonfatal loo max", D["nonfatal"]["loo_slope_max"], -0.148, 0.001)
chk("D nonfatal exFR slope", D["nonfatal"]["slope_excluding_FR"], -0.199, 0.001)
chk("D nonfatal exFR se", D["nonfatal"]["se_excluding_FR"], 0.088, 0.001)
chk("D nonfatal exFR p", D["nonfatal"]["p_excluding_FR"], 0.033, 0.0015)

# --- Employment-weighted results (Table 2C, Table 4 notes, Results 3.5) ---
E = EMP
chk("E coverage rows", E["coverage"]["n_rows"], 522, 0)
chk("E coverage countries", E["coverage"]["n_countries"], 31, 0)
for ind, mea, first, last, slope, phac, lo, hi in [
    ("fatal", "cv", 0.638, 0.570, -0.00331, 0.030, -0.00631, -0.00031),
    ("fatal", "theil", 0.188, 0.166, -0.00113, 0.240, -0.00301, 0.00075),
    ("fatal", "sd_log", 0.682, 0.662, -0.00098, 0.763, -0.00736, 0.00539),
    ("nonfatal", "cv", 0.585, 0.569, 0.00338, 0.071, -0.00028, 0.00704),
    ("nonfatal", "theil", 0.195, 0.180, 0.00149, 0.091, -0.00024, 0.00321),
    ("nonfatal", "sd_log", 0.961, 0.894, -0.00046, 0.828, -0.00461, 0.00369),
]:
    x = E["weighted"][ind][mea]
    chk(f"E {ind} {mea} first", x["first"], first, 0.001)
    chk(f"E {ind} {mea} last", x["last"], last, 0.001)
    chk(f"E {ind} {mea} slope", x["slope"], slope, 0.00001)
    chk(f"E {ind} {mea} p_hac", x["p_hac"], phac, 0.0015)
    chk(f"E {ind} {mea} ci lo", x["ci95_hac"][0], lo, 0.00001)
    chk(f"E {ind} {mea} ci hi", x["ci95_hac"][1], hi, 0.00001)

bw = E["beta_weighted"]
chk("E fatal beta slope", bw["fatal"]["slope"], -0.368, 0.001)
chk("E fatal beta se", bw["fatal"]["se"], 0.238, 0.001)
chk("E fatal beta p", bw["fatal"]["p"], 0.133, 0.0015)
chk("E fatal beta boot lo", bw["fatal"]["boot_ci95"][0], -1.329, 0.001)
chk("E fatal beta boot hi", bw["fatal"]["boot_ci95"][1], 0.378, 0.001)
chk("E nonfatal beta slope", bw["nonfatal"]["slope"], -0.125, 0.001)
chk("E nonfatal beta se", bw["nonfatal"]["se"], 0.067, 0.001)
chk("E nonfatal beta p", bw["nonfatal"]["p"], 0.075, 0.0015)
chk("E nonfatal beta boot lo", bw["nonfatal"]["boot_ci95"][0], -0.246, 0.001)
chk("E nonfatal beta boot hi", bw["nonfatal"]["boot_ci95"][1], 0.028, 0.001)

# --- Trajectories and beta (stage-2) ---
for ind, slope, se, p in [("fatal", -0.308, 0.179, 0.098), ("nonfatal", -0.184, 0.086, 0.043)]:
    b = RES["baseline_tertile_trajectory"][ind]["beta_cross_section"]
    chk(f"beta {ind} slope", b["slope"], slope, 0.001)
    chk(f"beta {ind} se", b["se"], se, 0.001)
    chk(f"beta {ind} p", b["p"], p, 0.0015)
for ind, grp, m08, m24, pct in [
    ("fatal", "low", 1.70, 1.25, -26.6), ("fatal", "mid", 3.08, 1.56, -49.4), ("fatal", "high", 4.83, 2.08, -56.9),
    ("nonfatal", "low", 485.51, 415.56, -14.4), ("nonfatal", "mid", 1791.73, 1042.42, -41.8),
    ("nonfatal", "high", 2869.46, 1629.52, -43.2),
]:
    g = RES["baseline_tertile_trajectory"][ind]["by_baseline_tertile"][grp]
    chk(f"traj {ind}/{grp} 2008", g["mean_r2008"], m08, 0.01)
    chk(f"traj {ind}/{grp} 2024", g["mean_r2024"], m24, 0.01)
    chk(f"traj {ind}/{grp} pct", g["pct_change"], pct, 0.1)

# --- balanced panel ---
bp = RES["balanced_panel"]["indicators"]
chk("bp fatal cv p", bp["fatal"]["cv_trend"]["p"], 0.320, 0.001)
chk("bp fatal sdlog p", bp["fatal"]["sd_log_trend"]["p"], 0.139, 0.001)
chk("bp nonfatal cv p", bp["nonfatal"]["cv_trend"]["p"], 0.0002, 0.0001)
chk("bp nonfatal sdlog p", bp["nonfatal"]["sd_log_trend"]["p"], 0.0044, 0.0001)

# --- Table 2 Panel B (stage-2 sensitivity p values) ---
sens_checks = {
    "drop2020": {"fatal": (0.955, 0.974), "nonfatal": (0.0004, 0.0046)},
    "drop2021": {"fatal": (0.784, 0.854), "nonfatal": (0.0005, 0.0055)},
    "drop2020_2021": {"fatal": (0.839, 0.852), "nonfatal": (0.0012, 0.0109)},
    "include_zeros": {"fatal": (0.665, 0.657), "nonfatal": (0.0003, 0.0049)},
}
for setting, vals in sens_checks.items():
    for ind, (pcv, pth) in vals.items():
        s = RES["sensitivity"][setting][ind]
        chk(f"sens {setting} {ind} cv", s["cv_trend"]["p"], pcv, 0.0015)
        chk(f"sens {setting} {ind} theil", s["theil_trend"]["p"], pth, 0.0015)

# --- citation order and completeness ---
cites = []
refs_start = TXT.index("## References")
for mm in re.finditer(r"\[(\d+(?:[,–-]\s*\d+)*)\]", TXT[:refs_start]):
    for part in re.split(r"[, ]+", mm.group(1)):
        part = part.strip()
        if not part:
            continue
        if "–" in part or "-" in part:
            a, b = re.split(r"[–-]", part)
            cites.extend(range(int(a), int(b) + 1))
        else:
            cites.append(int(part))
seen = []
for c in cites:
    if c not in seen:
        seen.append(c)
print("first-appearance order:", seen)
if seen != list(range(1, 16)):
    fails.append(f"citation first-appearance order not 1..15: {seen}")
for n in range(1, 16):
    if f"\n{n}. " not in TXT[refs_start:]:
        fails.append(f"reference {n} missing")

print("FAILS:", len(fails))
for f in fails:
    print(" -", f)
raise SystemExit(1 if fails else 0)
