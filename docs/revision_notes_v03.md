# Revision notes v0.3 — Eurostat ESAW convergence manuscript

- Date: 2026-12-23
- Base: Manuscript_draft_v0.2.md (retained unchanged)
- New: Manuscript_draft_v0.3.md

## Change (consistency correction only)

An internal consistency check of v0.2 found three statements that overstated the fatal-injury employment-weighted result, contradicting Table 2 Panel C and §3.5 (employment-weighted fatal CV slope −0.00331/year, HAC p = 0.030, 95% CI −0.00631 to −0.00031; weighted Theil p = 0.240; weighted log-SD p = 0.763):

1. Abstract: removed "employment weighting" from the list of settings with no trend; now states that under employment weighting only the CV declined (p = 0.030). Abstract remains 199 words (≤200).
2. Discussion ¶1: same correction, now "none of the three dispersion measures showed a trend under equal weighting, autocorrelation-robust inference or country-cluster bootstrap. After employment weighting, only the CV declined (p = 0.030)."
3. Conclusions: "Fatal dispersion showed no trend under equal weighting or autocorrelation-robust inference, and after employment weighting only the CV declined (p = 0.030)."

Header updated to DRAFT v0.3 with a one-line revision note. No data, analysis, tables, figures, citations or other wording changed.

## Verification

- `python check_numbers_v03.py`: FAILS 0; abstract 199 words; citation first-appearance order 1–15.
- `python _ops/scripts/writing_check.py`: passed.
- `gate_text.py`: FAIL 0 / WARN 0 (4 manual-check items unchanged).
- `writing-gate.py`: PASS_WITH_WARN (AI rate 54.4 low; 4 warnings all "robust", a statistical term).
