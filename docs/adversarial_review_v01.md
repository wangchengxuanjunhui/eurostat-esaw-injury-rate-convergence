# 独立对抗自审（Gate B）— Eurostat ESAW 欧洲工作事故率跨国趋同 v0.1

- Date: 2026-12-23
- Reviewer: external model `deepseek-v4-pro` via DeepSeek API (configured channel; `run_gateB.py`, raw reply `gateB_raw_reply.txt`).
- Reviewed: `Manuscript_draft_v0.1.md` full text (238 lines, 4 tables, 4 figure legends, 15 references).
- Verdict: **Major revision** (before submission).

## Answers to four gate questions

1. **Contribution and support.** Main contribution is a descriptive decomposition of Eurostat injury-rate dispersion showing between-baseline-tertile inequality fell while within-tertile inequality rose, and that overall non-fatal dispersion trends are scale-dependent. Supported for the tertile decomposition as computed, but not as a general convergence claim, because the auxiliary EU-cohort decomposition gives the opposite between-group direction for non-fatal injuries.
2. **Improvement over simplest benchmark.** Stronger than a plain table of national rates because it quantifies and decomposes dispersion over time; a rate table alone would show mean declines but not whether cross-country differences narrowed. Comparison is incomplete: lacks employment-weighted dispersion, fixed balanced-sample analysis for all years, and interval estimates for dispersion indices.
3. **Conclusions exceeding evidence.** Mostly cautious and explicitly disclaims causal inference. However, abstract and discussion treat the between-group share fall as robust despite the EU-cohort grouping showing the opposite non-fatal pattern; "catch-up by initially high-rate countries" goes mildly beyond the descriptive evidence.
4. **Likelihood of review and demands.** Scope fits Industrial Health as a cross-country occupational-injury surveillance description. Reviewers would demand autocorrelation-robust inference, employment-weighted sensitivity, explicit missing-data/break-flag handling, country-level data availability, and more caution about grouping-dependent conclusions.

## P0 / P1 / P2 items

- **P0**: replace OLS p-values/R² from n=17 annual dispersion observations with autocorrelation-robust HAC or bootstrap CIs; add employment-weighted sensitivity for all dispersion measures and beta regressions; report and interpret the EU-cohort decomposition prominently (non-fatal between-group share 35.9%→43.8%, opposite to tertile grouping); recompute Theil decomposition on a fixed sample across all years or justify changing samples (Table 3 mixes 29 in 2008 and 28 in 2024); provide supplementary country-year table plus analysis code/data.
- **P1**: clarify zero-cell handling across CV/Theil/log-SD/beta; provide break-flag/missingness table and sensitivity excluding break-flagged observations (not only whole years 2020/2021); add influence diagnostics for beta (especially excluding France for fatal injuries), leave-one-out or robust SE; report CIs for dispersion estimates and beta slopes; explain Table 2 fatal Theil 2024 (0.1156, 29-country cross-section) vs Table 3 total Theil 2024 (0.1158, 28-country decomposition sample); avoid "nominal significance" framing of beta without stressing n=28 endpoint design.
- **P2**: consider panel/mixed model using all years for beta; add sector/sex analyses or justify total-economy aggregation; pre-specify analysis plan and finalise STROBE/declarations; check Industrial Health abstract format.

## Top 3 fixes

1. Re-estimate all trend and beta inference with autocorrelation-robust/bootstrap CIs and employment-weighted sensitivity.
2. Present EU-cohort and baseline-tertile decompositions side by side; rewrite abstract/conclusion to state between-group convergence is scale- and grouping-dependent.
3. Add fixed balanced-sample analysis, full country-year supplementary table, and influence diagnostics (especially excluding France).

## Next actions (v0.2)

- Add HAC (Newey-West) or block-bootstrap CI for annual dispersion trends; add wild/percentile bootstrap CI for beta slopes; add leave-one-out influence for beta (fatal, excluding France).
- Add employment-weighted sensitivity (need employment denominators; to be sourced from Eurostat lfsa_egana or similar; if unavailable, report explicit limitation).
- Rewrite abstract/discussion/conclusion per P0-3 and P1-5; add Table 3 note on 28-country fixed sample; add Table 2 vs Table 3 sample note.
- Then: STROBE checklist, public repository, typeset review copy, Gate A, submission package.
