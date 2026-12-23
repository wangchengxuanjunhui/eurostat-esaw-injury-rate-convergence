# 数字溯源 · 阶段3-Eurostat事故趋同 Manuscript_draft_v0.1 / v0.2

> v0.2 新增数值来源：`results_v02_supplement.json`（脚本 `reanalysis_v02.py`）与 `results_v02_employment.json`（脚本 `reanalysis_v02_employment.py`，Eurostat `lfsa_egan2`）；核验脚本 `check_numbers_v02.py` 逐项断言 FAILS=0，摘要 193 词，引文首现顺序 1–15。
>
> v0.2 追加字段对照：
> - Table 2 Panel A 的 6 行 slope/SE/OLS p/HAC p/HAC CI/bootstrap CI/2008/2024：`A_dispersion_trend_inference.{fatal,nonfatal}.{cv,theil,sd_log}`；bootstrap p 同字段 `boot_p_two_sided`。
> - Table 3 Panel A（固定 28 国）：`B_fixed_sample_theil_decomp.{fatal,nonfatal}.{2008,2024}` 与 `.trend.{between,within,total}`（HAC p 与 CI 取自 trend 的 `p_hac`/`ci95_hac`）。
> - Table 3 Panel C（EU 队列）：`阶段2 results.json` → `theil_decomp_eu_cohort.{fatal,nonfatal}.by_year.{2008,2024}` 与 `.trend.between.p`（0.041 / 0.008）。
> - Table 2 Panel C 断点旗标：`C_break_flag_sensitivity.{fatal,nonfatal}.measures.{cv,theil,sd_log}.p_hac` 与 `.exclude_flags_except_2020.*.p_hac`；剔除格数 44/43、16 年。
> - Table 4 与 §3.4：`D_beta_influence.{fatal,nonfatal}`（slope、p_ols、boot_ci95、boot_p_two_sided、loo_slope_min/max、slope_excluding_FR、se_excluding_FR、p_excluding_FR）。
> - §3.5 与 Table 2 Panel C 就业加权：`results_v02_employment.json` → `weighted.{fatal,nonfatal}.{cv,theil,sd_log}` 与 `beta_weighted.{fatal,nonfatal}`；覆盖 522 国年/31 国 `coverage`。
> - §3.3 原文 `fatal between share 77.3%→19.4%、non-fatal 79.1%→50.9%` 为 v0.1 的 29 国横截面分解（Panel B），来自 `阶段2 results.json` → `theil_decomp_baseline_tertile`。

> 来源：`阶段2-Eurostat事故趋同/results.json`（脚本 `build_convergence_panel.py`，只读阶段1缓存）。
> 机械核验：`check_numbers_v01.py` 对本文全部关键数值逐项断言，FAILS=0；摘要 187 词（≤200）；引文首次出现顺序 1–15 连续。

| 稿件位置 | 数值 | 来源（results.json 路径 / 字段） |
|---|---|---|
| Abstract；§3.1 | fatal mean 3.17→1.69（−46.8%） | `fatal.cross_section.{2008,2024}.mean` |
| Abstract；§3.1 | non-fatal mean 1682.13→1008.59（−40.0%） | `nonfatal.cross_section.{2008,2024}.mean` |
| §3.1 | fatal median 3.29→1.39；non-fatal 1988.57→826.76 | `.cross_section.{2008,2024}.median` |
| §3.1 | 2008/2024 极值（0.55–7.96→0.32–3.61；72.97–4339.70→65.34–2621.94） | `.cross_section.{2008,2024}.min/.max` |
| Table 1 | 2008/2012/2016/2020/2024 n、mean、median、SD、CV、Theil、log-SD | `fatal/nonfatal.cross_section.[year]` |
| Abstract；Table 2A | fatal CV 0.501→0.481，slope −0.00018、SE 0.00138、p 0.898、R² 0.001 | `fatal.cross_section.cv_trend` + `.cv` |
| Table 2A | fatal Theil +0.00002（p 0.978）；log-SD +0.00036（p 0.863） | `fatal.cross_section.theil_trend/sd_log_trend` |
| Abstract；Table 2A | non-fatal CV +0.00708（p 0.0002）；Theil +0.00282（p 0.0023）；log-SD −0.00474（p 0.032） | `nonfatal.cross_section.*_trend` |
| §3.2 | 平衡面板 28 国 CV/log-SD 趋势 p | `balanced_panel.indicators` |
| Abstract；Table 2B | 剔除2020/2021/both、含零值敏感性 p | `sensitivity.{drop2020,drop2021,drop2020_2021,include_zeros}` |
| Abstract；Table 3 | fatal Theil 0.1216→0.1158，between 0.0940→0.0225（77.3%→19.4%），within 0.0276→0.0933 | `fatal.theil_decomp_baseline_tertile.by_year.{2008,2024}` |
| Table 3 | non-fatal 0.2431→0.2628，0.1924→0.1338（79.1%→50.9%），0.0507→0.1290 | `nonfatal.theil_decomp_baseline_tertile.by_year.{2008,2024}` |
| Table 3 | between/within/total 年趋势 | `.theil_decomp_baseline_tertile.trend` |
| §3.3 | EU 队列 between share 33.9→13.7%（p 0.041）；35.9→43.8%（p 0.008） | `.theil_decomp_eu_cohort` |
| Abstract；Table 4 | 三分位均值、百分比变化、beta slope/SE/p/R² | `baseline_tertile_trajectory.{fatal,nonfatal}` |
| §3.4 | 国家层示例（BE/RO/LT/FR/EL/MT/NO/LV 数值） | 由 `accident_rates_panel.csv` 与 `results.md` §5 抄录，未由 check 脚本断言 |
| §2.2 | 31 国×17 年=527；515 有值；12 缺失；5 零值 | `sample`（n_countries, years, missing, zeros） |

## 核查备注

- 2024 年 Theil 在 `cross_section` 为 0.2653（n=29，全样本），在三分位分解样本为 0.2628（n=28，仅有 2008 基线的国家）；两处口径不同，稿件已分别标明，未混用。
- 2024 年 fatal mean 为 1.685，正文四舍五入 1.69；非致死 1008.591 → 1,008.59。
- 231 个引文编号/数字断言均由 `check_numbers_v01.py` 逐项核对（FAILS=0）。
