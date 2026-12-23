# eurostat-esaw-injury-rate-convergence

Analysis code and derived results for a descriptive ecological analysis of cross-country convergence in reported occupational injury incidence rates (per 100,000 workers, NACE total) across 31 European countries, 2008–2024, using public Eurostat ESAW data.

## Study summary

- Data: Eurostat ESAW fatal accidents at work by NACE Rev. 2 activity (`hsw_n2_02`) and non-fatal accidents at work by NACE Rev. 2 activity and sex (`hsw_n2_01`), incidence rates per 100,000 workers (unit `RT_INC`), total economy (`nace_r2 = TOTAL`), `sex = T` for the non-fatal series; annual data retrieved from the Eurostat dissemination API (JSON-stat 2.0) on 23 December 2026 (tables last updated 21 October 2026).
- Sample: 31 countries × 17 years = 527 potential cells per indicator; 515 published cells for each indicator; 12 missing cells (HR 2008–2009, IS 2008–2010 and 2024, UK 2019–2024); five zero cells (fatal: IS 2011–2013 and 2021; non-fatal: IS 2021) retained in level summaries but excluded from log-scale measures and ratios; balanced-panel sensitivity n = 28 countries.
- Levels: the cross-country mean fatal rate fell from 3.17 to 1.69 per 100,000 (−46.8%) and the non-fatal rate from 1,682 to 1,009 per 100,000 (−40.0%).
- Fatal dispersion showed no trend under equal weighting, HAC inference or country-cluster bootstrap; under employment weighting only the CV declined (−0.00331 per year, HAC p = 0.030).
- Non-fatal equal-weighted CV and Theil index increased (HAC p < 0.001), but the country-cluster bootstrap interval included zero and employment-weighted trends were not significant (p = 0.071 and 0.091).
- Theil decomposition of the fixed 28-country balanced sample by baseline-rate tertiles: the between-group share fell (fatal 80.0% to 20.9%; non-fatal 81.0% to 51.5%) while the within-group share rose; under EU-cohort grouping the non-fatal between-group share rose instead (35.9% to 43.8%).
- Beta convergence 2008→2024: supported for non-fatal injuries (bootstrap 95% CI −0.310 to −0.051) but not for fatal injuries (95% CI −0.777 to 0.119; leave-out-France slope −0.149, p = 0.316).
- The analysis is descriptive and exploratory; it does not estimate causal effects and does not claim a single direction of convergence (direction depends on dispersion measure, weighting and grouping).

## Repository contents

- `code/stage1_convergence.py` — stage-1 Eurostat API download and data coverage checks.
- `code/build_convergence_panel.py` — panel construction, dispersion measures (CV, Theil, log-SD), OLS trends, Theil decomposition by baseline tertile and EU cohort, beta convergence and sensitivity analyses; writes `results/`.
- `code/reanalysis_v02.py` — HAC (Newey–West, lag 2) inference, country-cluster bootstrap (2,000 replicates, seed 20261223), fixed 28-country decomposition, break-flag sensitivity, beta influence diagnostics.
- `code/reanalysis_v02_employment.py` — employment-weighted sensitivity using Eurostat `lfsa_egan2` (age 15–64, NACE total).
- `code/make_figures.py` — Figures 1–4 (600 dpi PNG/TIF) and `figure_sources.json`.
- `code/check_numbers_v03.py` — assertions confirming manuscript numbers against the results files.
- `results/` — derived panel and country groups, `results.json`, stage-1 feasibility JSON, v0.2 supplementary results, employment-weighted results and the cached employment table.
- `figures/` — Figures 1–4 (600 dpi PNG) and `figure_sources.json`.
- `docs/` — data dictionary, analysis plan, results summaries, adversarial self-review, revision notes, STROBE checklist, numbers traceability, verified references.
- `data_cache/` — raw Eurostat JSON-stat responses used by stage 1.
- `manuscript/Manuscript_draft_v0.3.md` — manuscript draft (Industrial Health format).

## Reproducing

1. Run `python code/stage1_convergence.py` to retrieve the two Eurostat indicator tables from the dissemination API (or use the cached JSON-stat files in `data_cache/`).
2. Run `python code/build_convergence_panel.py` to rebuild the panel and `results.json`.
3. Run `python code/reanalysis_v02.py` and `python code/reanalysis_v02_employment.py`.
4. Run `python code/make_figures.py` and `python code/check_numbers_v03.py`.

The scripts use the original project directory layout for cache paths (`阶段1-Eurostat事故趋同/_cache` etc.); adjust the path constants at the top of a script if you clone the repository elsewhere.

## Data availability

Eurostat ESAW indicator tables are publicly available from the Eurostat Data Browser (https://ec.europa.eu/eurostat/databrowser/; indicators `hsw_n2_01` and `hsw_n2_02`) and the employment table `lfsa_egan2` through the Eurostat dissemination API. This repository contains derived aggregate data, analysis code, results, figures and documentation only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968.
