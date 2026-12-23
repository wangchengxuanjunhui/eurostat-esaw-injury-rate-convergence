> **DRAFT v0.3 — Industrial Health submission format (internal review draft; author block and declarations to be finalised).** Prepared 2026-12-23 for round-005 candidate 1. v0.2 revises v0.1 in response to independent adversarial review (Gate B, deepseek-v4-pro, major revision): autocorrelation-robust and country-cluster bootstrap inference, fixed 28-country Theil decomposition, EU-cohort decomposition presented alongside, break-flag sensitivity, beta influence diagnostics and employment-weighted sensitivity. Unstructured abstract, numeric citations in order of first citation, 4 tables, 4 figure legends, 3 Industrial Health self-citations. Descriptive ecological analysis; no causal claims. v0.3 corrects three statements in the Abstract, Discussion and Conclusions on employment-weighted fatal dispersion to match Table 2 Panel C and §3.5 (only the weighted fatal CV declined, p = 0.030; weighted Theil and log-SD showed no trend); no data, tables, figures or other wording changed.

# Cross-country convergence of reported occupational injury rates in 31 European countries, 2008–2024: a descriptive ecological analysis

**Running title:** CONVERGENCE OF EUROPEAN OCCUPATIONAL INJURY RATES

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

Reported occupational injury rates have declined in Europe, but whether national rates have converged is uncertain. We analysed fatal and non-fatal occupational injury incidence rates per 100,000 workers (NACE total) from Eurostat for 31 countries, 2008–2024. Cross-country dispersion was summarised by the coefficient of variation (CV), the Theil index and the log-scale standard deviation (SD); the Theil index was decomposed by baseline-rate tertiles and by EU cohort; beta convergence was assessed from 2008 to 2024. Fatal rates fell from 3.17 to 1.69 and non-fatal rates from 1,682 to 1,009 per 100,000 (−46.8% and −40.0%). Fatal dispersion showed no trend under equal weighting, autocorrelation-robust inference or country-cluster bootstrap, and under employment weighting only the CV declined (p = 0.030). For non-fatal injuries, equal-weighted CV and Theil index increased (HAC p < 0.001) but the country-cluster bootstrap interval included zero and employment-weighted trends were not significant (p = 0.071 and 0.091); the log-SD decline was not consistent across inference methods. The tertile between-group share fell (fatal 80.0% to 20.9%; non-fatal 81.0% to 51.5%), whereas the EU-cohort between-group share for non-fatal injuries rose (35.9% to 43.8%). Beta convergence was supported for non-fatal (bootstrap 95% CI −0.310 to −0.051) but not fatal injuries.

**Key words:** Occupational injuries, Accidents at work, Cross-country comparison, Convergence, Surveillance, Eurostat

---

## 1. INTRODUCTION

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. In Europe, national occupational injury statistics are reported to Eurostat under the European Statistics on Accidents at Work (ESAW) framework and provide the main basis for comparing injury rates across countries [2]. These reported rates vary widely between countries and over time, and their interpretation is constrained by differences in case definitions, coverage of reporting systems, reference populations and national reporting practices [3,4].

Previous European analyses have described levels and correlates of reported injury rates rather than whether national rates have converged. Rađenović [5] summarised the economic significance and sectoral composition of workplace accidents in the European Union, and Benavides et al. [6] described fatal occupational injury rates in five European countries. Castaldo et al. [7] used Eurostat data for 27 countries in 2010–2018 and found that production-system characteristics, business-cycle indicators and territorial variables explained much of the cross-country heterogeneity, including a non-linear relationship between national income and workplace accidents. Studies of national notification and insurance systems have additionally examined trends within individual countries, including non-fatal occupational accidents in Brunei Darussalam [8], occupational injuries in the construction industry in Northern Italy [9], and disparities in fatal injury rates between foreign and Korean workers in South Korea [10]. These studies document both the heterogeneity and the temporal change of reported injury statistics, but they do not test whether the differences between countries narrowed over time.

The convergence framework developed in the economic growth literature distinguishes two empirical questions [11,12]. Sigma convergence asks whether the dispersion of a measure across units declines over time. Beta convergence asks whether units with higher initial levels subsequently change more slowly, or decline more, so that initial levels and subsequent change are negatively related. Both concepts are descriptive: they describe patterns in published aggregates and do not identify the mechanisms producing them. For an inequality measure that can be decomposed additively into between-group and within-group components, such as the Theil index [13], the total cross-country dispersion can be further separated into differences between groups of countries (for example, groups defined by the baseline level) and differences among countries within the same group. Because such decompositions depend on the grouping chosen, an apparently clear pattern under one grouping may not hold under another.

The present study describes the cross-country convergence of reported fatal and non-fatal occupational injury rates across 31 European countries over 2008–2024. It asked: (i) how the level and dispersion of national injury rates changed over the period; (ii) whether cross-country dispersion showed sigma convergence; (iii) how the Theil index decomposed into between-group and within-group components by baseline rate tertile and by EU cohort; and (iv) whether countries with higher baseline rates experienced a larger subsequent decline (beta convergence). The analysis is descriptive and ecological.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union [2]. Two annual indicators were used: fatal accidents at work by NACE Rev. 2 activity (hsw_n2_02) and non-fatal accidents at work by NACE Rev. 2 activity and sex (hsw_n2_01), both expressed as incidence rates per 100,000 workers (unit RT_INC) and restricted to the total economy (NACE Rev. 2 total, `nace_r2 = TOTAL`). The non-fatal series was further restricted to both sexes combined (`sex = T`). The definitions and reporting rules follow the ESAW summary methodology [14]. All figures are published national aggregates; no individual-level data were used. Employment counts for the weighted sensitivity analysis were taken from the Eurostat dataset `lfsa_egan2` (employment by sex, age and NACE Rev. 2 activity; sex = T, age = Y15-64, activity = TOTAL, unit = thousand persons), retrieved on December 23, 2026.

Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 23, 2026; both injury indicator tables were last updated on October 21, 2026. Thirty-one two-letter country codes were included: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Four aggregate codes (EU27_2020, EU28, EU27_2007 and EU15) were excluded. The study period was 2008–2024, providing up to 17 annual observations per country.

### 2.2 Sample construction and data preparation

The country-year matrix contained 31 countries × 17 years = 527 potential cells for each indicator. Cells without a published value were treated as missing. Five cells with a reported value of zero (fatal: Iceland 2011, 2012, 2013 and 2021; non-fatal: Iceland 2021) were retained in level summaries but treated as missing in log-transformed measures and ratios. The main analysis therefore excluded these zero cells; a sensitivity analysis retained them.

Eurostat attaches status flags to published cells. Break-in-series flags (`b`) indicate a series break and provisional flags (`p`) indicate a provisional value. Break flags were present for 44 fatal and 42 non-fatal country-years, and one non-fatal cell (Greece 2023) was provisional. In 2020, almost all reporting countries carried a break flag. Other break flags applied to individual countries and years. In the main analysis flags were used to interpret the series and were not treated as missing values, because excluding them would remove most of the 2020 observations. A sensitivity analysis excluded all country-years carrying a break or provisional flag; because this left fewer than 10 countries in 2020 for both indicators (0 fatal and 1 non-fatal), the trend for that analysis was estimated over the 16 years 2008–2019 and 2021–2024. A further sensitivity analysis excluded flagged country-years outside 2020 while retaining all 2020 observations.

Because the completeness of the panel changed over time, a balanced panel of 28 countries with all 17 annual observations and no zero values was used as a sensitivity analysis and as the fixed sample for the primary Theil decomposition. The 31-country sample includes countries that joined the reporting system during the period (Croatia first appears in 2010; Iceland in 2011) and excludes the United Kingdom after 2018, when it stopped reporting to Eurostat.

### 2.3 Measures and statistical analysis

For each year and indicator, we summarised the cross-country distribution by the number of countries with a value, the mean, median, standard deviation (SD), coefficient of variation (CV = SD/mean), the Theil index, and the standard deviation of the natural log rate (log-SD). The Theil index for country rates $r_i$ with mean $\mu$ was computed as

$T = \frac{1}{n} \sum_{i=1}^{n} \frac{r_i}{\mu} \ln\left(\frac{r_i}{\mu}\right)$

and decomposed into between-group and within-group components for a fixed grouping of countries [13]. The primary decomposition used the fixed 28-country balanced sample throughout all 17 years, with tertiles defined within that sample by the 2008 rate (low 10, middle 9, high 9 countries for both indicators), so that the same countries contributed to every year. The decomposition of the larger cross-section of 29 countries with a 2008 value (tertile sizes 9, 9 and 10 for fatal injuries and 10, 8 and 10 for non-fatal injuries) is retained for comparison. An auxiliary grouping classified countries by EU cohort (EU15 excluding the United Kingdom, n = 14; EU13, n = 13; other countries, n = 4). The decomposition was checked to sum to the total in every year.

Sigma convergence was assessed from the year-by-year trend in each dispersion measure over 2008–2024 (n = 17). For each measure, an ordinary least squares regression of the annual value on calendar year provided a slope, ordinary standard error, p value and R². Because annual dispersion observations may be serially correlated, Newey–West heteroskedasticity- and autocorrelation-consistent (HAC) standard errors with lag 2 were also computed, together with a 95% HAC confidence interval. A country-cluster bootstrap (countries resampled with replacement, 2,000 replicates, seed 20261223) provided an alternative 95% percentile interval that reflects which countries are included in the sample. A negative slope was interpreted as sigma convergence, a positive slope as sigma divergence and a slope not distinguishable from zero as no trend; two-sided tests were used. p values from the ordinary regression, the HAC regression and the country-cluster bootstrap were reported side by side.

Beta convergence was assessed by regressing the change in the natural log rate from 2008 to 2024 on the 2008 log rate for the 28 countries with values at both endpoints. A negative slope indicates that countries with higher baseline rates had smaller increases or larger decreases. Interval estimates for the beta slope were obtained from a country-level bootstrap (2,000 replicates, seed 20261223), and influence was assessed by leave-one-country-out refits, with the most influential country reported. Mean rates by baseline tertile in 2008 and 2024, and their percentage change, describe the same pattern.

Sensitivity analyses repeated the dispersion trends after excluding 2020, excluding 2021, excluding both years, retaining zero cells, excluding break- or provisional-flagged country-years, excluding flagged country-years outside 2020, and restricting to the 28-country balanced panel. An employment-weighted sensitivity analysis repeated all dispersion measures and the beta regression using each country's share of total employment (from `lfsa_egan2`, 522 country-years, 31 countries) as weight; weighted CV and weighted Theil were computed from weighted moments, weighted log-SD from the weighted standard deviation of the log rate, and weighted beta used 2008 employment as weight. Analyses were otherwise unweighted, giving each country equal weight, and were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1, SciPy 1.18.1 and statsmodels 0.15.0.

### 2.4 Study size, bias and missing data

All country-years with a published value were included; no a priori sample size or power calculation was performed. The main cross-sections contained 29–31 countries and the 2008–2024 beta analysis contained 28 countries. Potential sources of bias include differences between national reporting systems in case definitions, coverage, reference population and reporting completeness, changes in reporting practice over time (as indicated by break flags), and ecological confounding by economic structure and labour-market composition. Missing values were not imputed. The study is reported in line with the STROBE statement [15].

---

## 3. RESULTS

### 3.1 Sample coverage and rate levels

The panel comprised 31 countries and 17 years. Each indicator had 515 of 527 country-year cells with a value; the 12 missing cells were identical for both indicators (Croatia 2008–2009; Iceland 2008–2010 and 2024; United Kingdom 2019–2024). Five zero cells were excluded from the main analysis. The number of countries contributing a cross-sectional value ranged from 29 to 31 across years, and the number with values at both 2008 and 2024 was 28. Employment counts for the weighted analysis were available for 522 country-years across 31 countries.

Table 1 shows the cross-country distribution in selected years. The mean fatal injury rate declined from 3.17 per 100,000 workers in 2008 to 1.69 in 2024 (−46.8%), and the median declined from 3.29 to 1.39. The mean non-fatal rate declined from 1,682.13 per 100,000 in 2008 to 1,008.59 in 2024 (−40.0%), with the median falling from 1,988.57 to 826.76. In 2008, the fatal rate ranged from 0.55 (United Kingdom) to 7.96 (Romania) and the non-fatal rate from 72.97 (Romania) to 4,339.70 (Spain); in 2024, the corresponding ranges were 0.32 (Netherlands) to 3.61 (France) for fatal injuries and 65.34 (Romania) to 2,621.94 (France) for non-fatal injuries.

### 3.2 Sigma convergence

Table 2 Panel A shows annual trends in the three dispersion measures with ordinary, HAC and country-cluster bootstrap inference. For fatal injuries, none of the measures showed a trend under any inference: the CV moved from 0.501 to 0.481 (slope −0.00019 per year; OLS p = 0.893; HAC p = 0.859, 95% HAC CI −0.00228 to 0.00191; country-cluster bootstrap 95% CI −0.00774 to 0.00762), the Theil index from 0.1216 to 0.1156 (slope +0.00002; HAC p = 0.976; HAC CI −0.00107 to 0.00111; bootstrap CI −0.00381 to 0.00355) and the log-SD from 0.5477 to 0.5345 (slope +0.00036; HAC p = 0.842; HAC CI −0.00322 to 0.00395; bootstrap CI −0.01157 to 0.01064).

For non-fatal injuries, the equal-weighted raw-scale relative measures increased while the log-scale measure declined, but the three forms of inference were not concordant. The CV rose from 0.661 to 0.720 (slope +0.00709 per year; OLS p = 0.0002; HAC p < 0.001, 95% HAC CI 0.00436 to 0.00983; country-cluster bootstrap 95% CI −0.00172 to 0.01488, bootstrap p = 0.112) and the Theil index from 0.2431 to 0.2653 (slope +0.00282; HAC p < 0.001, HAC CI 0.00142 to 0.00423; bootstrap CI −0.00257 to 0.00757, bootstrap p = 0.314). The log-SD declined from 1.0392 to 0.9656 (slope −0.00474; OLS p = 0.032; HAC p = 0.052, HAC CI −0.00953 to 0.00005; bootstrap CI −0.01530 to 0.00908, bootstrap p = 0.447). Thus the equal-weighted non-fatal trends did not persist when countries were resampled as clusters.

In the 28-country balanced panel, the fatal CV moved from 0.471 to 0.484 (slope +0.0015, p = 0.320) and the log-SD showed no trend (p = 0.139). For non-fatal injuries, the balanced-panel CV rose from 0.656 to 0.712 (p = 0.0002) and the log-SD declined from 1.056 to 0.979 (p = 0.0044), matching the full-sample pattern.

### 3.3 Between- and within-group decomposition

Table 3 shows the Theil decomposition. In the primary fixed 28-country sample with tertiles defined within that sample, the fatal between-group share fell from 80.0% in 2008 to 20.9% in 2024 (between component 0.0831 to 0.0242; within component 0.0208 to 0.0916; total 0.1038 to 0.1158), with an annual between-group trend of −0.00254 (HAC p < 0.001, 95% CI −0.00329 to −0.00178), a within-group trend of +0.00339 (HAC p < 0.001, CI 0.00187 to 0.00492) and a total trend of +0.00086 (HAC p = 0.164). For non-fatal injuries the between-group share fell from 81.0% to 51.5% (0.1969 to 0.1354; within 0.0460 to 0.1274; total 0.2429 to 0.2628), with a between-group trend of −0.00303 (HAC p < 0.001, CI −0.00425 to −0.00181), a within-group trend of +0.00560 (HAC p < 0.001, CI 0.00391 to 0.00730) and a total trend of +0.00257 (HAC p = 0.0006, CI 0.00110 to 0.00404). The decomposition of the 29-country 2008 cross-section gave similar directions (fatal between-group share 77.3% to 19.4%; non-fatal 79.1% to 50.9%), so the change in sample composition was not the source of the tertile pattern.

Under the auxiliary EU-cohort grouping, the between-group share for fatal injuries fell from 33.9% in 2008 to 13.7% in 2024 (between-group trend p = 0.041), whereas the between-group share for non-fatal injuries rose from 35.9% to 43.8% (between-group trend p = 0.008), the opposite direction to the tertile grouping. The tertile and cohort decompositions of the same non-fatal series therefore point in opposite directions.

### 3.4 Baseline tertile trajectories and beta convergence

Table 4 shows mean rates by baseline tertile. For fatal injuries, mean rates declined by 26.6% in the low tertile (1.70 to 1.25), by 49.4% in the middle tertile (3.08 to 1.56) and by 56.9% in the high tertile (4.83 to 2.08). The cross-sectional beta slope was −0.308 (SE 0.179, OLS p = 0.098, R² 0.102, n = 28), with a country bootstrap 95% CI of −0.777 to 0.119 (bootstrap p = 0.165). The leave-one-country-out slope ranged from −0.440 to −0.149; France was the most influential country, and excluding France the slope was −0.149 (SE 0.146, p = 0.316). For non-fatal injuries, the declines were 14.4% (485.51 to 415.56), 41.8% (1,791.73 to 1,042.42) and 43.2% (2,869.46 to 1,629.52) in the low, middle and high tertiles, respectively; the beta slope was −0.184 (SE 0.086, OLS p = 0.043, R² 0.149, n = 28), with a bootstrap 95% CI of −0.310 to −0.051 (bootstrap p = 0.026) and a leave-one-out range of −0.200 to −0.148. Excluding France the non-fatal slope was −0.199 (SE 0.088, p = 0.033). Employment-weighted beta slopes were −0.368 (SE 0.238, p = 0.133; bootstrap CI −1.329 to 0.378) for fatal injuries and −0.125 (SE 0.067, p = 0.075; bootstrap CI −0.246 to 0.028) for non-fatal injuries.

Inspection of individual series showed that several high-baseline countries recorded large declines over the period (for example, for fatal injuries Belgium 3.64 to 0.94, Romania 7.96 to 2.83 and Lithuania 6.04 to 2.24; for non-fatal injuries Greece 884 to 127, Malta 2,004 to 472 and Norway 2,425 to 673), whereas some countries in the lower tertiles moved in the opposite direction (for example, France 1.56 to 3.61 for fatal injuries and Latvia 174 to 248 for non-fatal injuries). France's rise for fatal injuries was the main country-level counter-movement in the low tertile; the 2008 fatal rate for the United Kingdom and Iceland's missing endpoints were not part of the 28-country beta sample.

### 3.5 Sensitivity analyses

Table 2 Panel B summarises the earlier sensitivity analyses. Excluding 2020, excluding 2021, excluding both years, or retaining the five zero cells left the conclusions unchanged: fatal dispersion measures showed no trend in every setting (CV trend p ranged from 0.665 to 0.955; Theil p from 0.657 to 0.974), whereas the non-fatal CV trend remained positive (p between 0.0003 and 0.0012) and the non-fatal Theil trend remained positive (p between 0.0046 and 0.0109).

Table 2 Panel C summarises the v0.2 sensitivity analyses. Excluding break- or provisional-flagged country-years (44 fatal and 43 non-fatal cells removed; 16 years used) left fatal measures without trend (CV HAC p = 0.499; Theil p = 0.524; log-SD p = 0.743) and kept the non-fatal CV (HAC p < 0.001) and Theil (p = 0.002) increases, while the non-fatal log-SD decline became non-significant (HAC p = 0.130). Excluding flagged country-years outside 2020 gave the same directions (non-fatal CV p < 0.001; Theil p = 0.001; log-SD p = 0.155). After employment weighting, only the fatal CV showed a negative trend (−0.00331 per year, HAC p = 0.030, CI −0.00631 to −0.00031); fatal weighted Theil (p = 0.240) and log-SD (p = 0.763) showed no trend, and non-fatal weighted CV (p = 0.071), Theil (p = 0.091) and log-SD (p = 0.828) showed no significant trend. The balanced-panel results (§3.2) were also consistent with the main analysis.

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat data for 31 European countries found that the cross-country mean fatal occupational injury rate declined by 46.8% and the mean non-fatal rate by 40.0% between 2008 and 2024. These declines were not accompanied by a single consistent pattern of cross-country convergence. For fatal injuries, none of the three dispersion measures showed a trend under equal weighting, autocorrelation-robust inference or country-cluster bootstrap. After employment weighting, only the CV declined (p = 0.030). For non-fatal injuries, the direction depended on the measurement scale and on how the data were weighted: equal-weighted CV and Theil index rose and the log-SD fell, but the country-cluster bootstrap intervals for the CV and Theil trends spanned zero and employment-weighted trends were not significant. The tertile between-group share fell while within-group dispersion rose under both indicators, yet under the EU-cohort grouping the non-fatal between-group share moved in the opposite direction.

The decomposition makes the structure of the change more visible than a single summary statistic, but it also shows that the between-group pattern depends on the grouping. In the fixed 28-country tertile decomposition, the between-group share fell from 80.0% to 20.9% for fatal injuries and from 81.0% to 51.5% for non-fatal injuries while the within-group component grew. This pattern corresponds to catch-up by initially high-rate countries, consistent with the negative (though not significant for fatal injuries) cross-sectional beta slopes and with the monotonic gradient in percentage declines across tertiles. Under the EU-cohort grouping, however, the non-fatal between-group share rose from 35.9% to 43.8% over the same period. The two groupings partition the same trajectories differently; the tertile grouping compares initially low- and high-rate countries, whereas the cohort grouping contrasts country groupings that share institutional and reporting traditions. Describing between-group convergence as a property of the data without naming the grouping would therefore be misleading.

The choice of dispersion measure and weighting matters for interpretation. For non-fatal injuries, the equal-weighted CV and Theil index rose by roughly 9–10% over the period whereas the log-scale SD declined by about 7%. Raw-scale relative measures weight high-rate countries more heavily because the mean and SD are expressed on the original scale; the log-scale SD gives equal weight to proportional differences. Employment weighting, which weights each country by its share of total employment, removed even the equal-weighted raw-scale trend: non-fatal weighted CV and Theil trends had p values of 0.071 and 0.091. For fatal injuries, the only negative trend under employment weighting was the weighted CV (p = 0.030), with the weighted Theil and log-SD showing no trend. The interval estimates reinforce the caution: with 17 annual observations and 28–31 countries, the country-cluster bootstrap intervals are wide, and the equal-weighted non-fatal CV and Theil trends did not remain distinguishable from zero when countries were resampled. Reporting several measures, weighting schemes and inference approaches avoids presenting one scale-dependent direction as the conclusion.

The beta convergence results show a similar asymmetry. The non-fatal slope was −0.184 and remained distinguishable from zero under the country-cluster bootstrap and after excluding any single country (leave-one-out range −0.200 to −0.148). The fatal slope was −0.308 in the ordinary regression, but its bootstrap interval included zero and it was sensitive to France, whose fatal rate rose from 1.56 to 3.61 per 100,000 in the low-baseline group: excluding France the slope was −0.149 (p = 0.316). Employment-weighted beta slopes were smaller and not significant for either indicator. The fatal beta estimate is therefore best read as a descriptive association driven partly by one country, not as evidence of systematic catch-up.

The results should be read alongside earlier descriptions of European occupational injury statistics. Castaldo et al. [7] found that productive-system characteristics, business-cycle indicators and territorial variables explained cross-country heterogeneity in Eurostat accident data for 27 countries in 2010–2018, and reported a non-linear relation with national income. The present analysis complements that work by describing the temporal dimension of inequality rather than its correlates. National and regional studies have also reported substantial variation in reported trends, including increases in notified non-fatal accidents in Brunei Darussalam [8], temperature-related variation in construction injuries in Northern Italy [9], and large differences in fatal injury rates between worker groups in South Korea [10]. These observations are consistent with the view that reported injury rates reflect both the underlying distribution of workplace hazards and the coverage and classification practices of national reporting systems [3,4,14].

Several aspects of measurement limit what can be concluded from these series. First, the fatal and non-fatal indicators have different reporting thresholds and coverage: the fatal series is based on deaths occurring in accidents at work, whereas the non-fatal series is based on reported accidents causing more than three days of absence from work, and the completeness and case definition of both vary across countries [3,14]. Second, break-in-series flags were present in 44 fatal and 42 non-fatal country-years, concentrated in 2020 when nearly all countries carried a break flag; excluding all flagged country-years removed 2020 almost entirely but did not change the direction of any dispersion trend, although the non-fatal log-SD decline became non-significant. Third, reporting coverage changed over the period: the United Kingdom stopped reporting after 2018, Croatia and Iceland entered the series during the period, and Iceland reported zero fatal injuries in four years. Fixing the sample to the 28 countries present at both endpoints gave the same tertile decomposition directions, and the country-cluster bootstrap explicitly accounts for the set of countries included. Fourth, the 2020–2024 period includes the COVID-19 pandemic and associated changes in economic activity and in the composition of the workforce; the series do not allow those changes to be separated from other influences on injury rates. Fifth, the employment weights are national total-employment counts for 15–64-year-olds and do not adjust for differences in the industry composition of employment across countries.

### Limitations

This is an ecological analysis of published aggregate statistics; it cannot estimate individual-level injury risk, identify causal effects of national policies or economic conditions, or separate changes in occupational risk from changes in reporting and recording. The series cover the total economy by NACE activity and both sexes combined for non-fatal injuries; age- and sex-specific patterns and sectoral heterogeneity within countries were not examined. The tertile groups were defined post hoc and contain 8–10 countries each, and the between-group decomposition was sensitive to whether tertiles or EU cohorts were used as the grouping. The annual dispersion series contains 17 observations; HAC standard errors with lag 2 and a country-cluster bootstrap were used to address serial correlation and country composition, but both intervals remain wide and the p values are descriptive. Break flags and missing endpoints mean that the series are not fully comparable over time or between countries, and the zero values were handled by exclusion from the main analysis with a retained-zero and a flagged-observation sensitivity analysis. The employment-weighted analysis uses total employment rather than sector-specific or exposure-specific denominators. No covariates for reporting-system quality, economic structure, industry composition or national income were included in the descriptive model. The analysis was not pre-registered, and STROBE reporting was followed where applicable [15].

### Conclusions

Across 31 European countries in 2008–2024, reported fatal and non-fatal occupational injury rates declined, but cross-country differences did not show a single consistent direction of convergence. Fatal dispersion showed no trend under equal weighting or autocorrelation-robust inference, and after employment weighting only the CV declined (p = 0.030). For non-fatal injuries, the direction depended on the measurement scale, the weighting of countries and the grouping used for decomposition: the tertile between-group share fell while within-group dispersion rose, the EU-cohort between-group share rose, and employment-weighted trends were not significant. Reports on progress in reducing occupational injuries across Europe should therefore present both level changes and several dispersion measures, and should state the weighting and grouping on which any convergence claim rests.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** [To be completed in submission version: publicly available aggregate Eurostat statistics; no individual-level data.]
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicators hsw_n2_01 and hsw_n2_02); employment data from `lfsa_egan2`. Derived datasets, analysis scripts and results will be deposited in a public repository.
- **Competing interests:** [To be completed.]
- **Funding:** [To be completed.]
- **Authors' contributions:** [To be completed.]
- **Acknowledgements:** [To be completed.]
- **Use of artificial intelligence or AI-assisted technologies:** [To be completed.]
- **Reporting guideline:** STROBE [15]; a STROBE checklist will accompany the submission.

---

## Tables

### Table 1. Cross-country distribution of reported occupational injury incidence rates (per 100,000 workers) in 31 European countries, selected years, 2008–2024

| Indicator | Year | Countries, n | Mean | Median | SD | CV | Theil T | log-SD |
|---|---|---|---|---|---|---|---|---|
| Fatal | 2008 | 29 | 3.17 | 3.29 | 1.59 | 0.501 | 0.1216 | 0.5477 |
| Fatal | 2012 | 30 | 2.58 | 2.32 | 1.37 | 0.531 | 0.1434 | 0.6237 |
| Fatal | 2016 | 31 | 2.35 | 2.10 | 1.25 | 0.533 | 0.1322 | 0.5474 |
| Fatal | 2020 | 30 | 2.00 | 1.76 | 0.99 | 0.494 | 0.1259 | 0.5969 |
| Fatal | 2024 | 29 | 1.69 | 1.39 | 0.81 | 0.481 | 0.1156 | 0.5345 |
| Non-fatal | 2008 | 29 | 1,682.13 | 1,988.57 | 1,111.43 | 0.661 | 0.2431 | 1.0392 |
| Non-fatal | 2012 | 31 | 1,301.99 | 957.32 | 860.58 | 0.661 | 0.2417 | 0.9880 |
| Non-fatal | 2016 | 31 | 1,179.14 | 938.98 | 859.68 | 0.729 | 0.2637 | 0.9551 |
| Non-fatal | 2020 | 30 | 1,034.64 | 777.59 | 776.43 | 0.750 | 0.2834 | 0.9820 |
| Non-fatal | 2024 | 29 | 1,008.59 | 826.76 | 726.63 | 0.720 | 0.2653 | 0.9656 |

Five zero cells (fatal Iceland 2011, 2012, 2013, 2021; non-fatal Iceland 2021) are excluded from the main analysis; countries with a zero value are treated as missing in that year. Theil T and log-SD are equal-country-weighted. The 2024 cross-section includes all 29 countries with a 2024 value (the fixed 28-country decomposition sample is reported in Table 3 Panel A).

### Table 2. Trends in cross-country dispersion of reported occupational injury rates, 2008–2024

**Panel A. Annual trend in dispersion measures (n = 17 years): ordinary least squares, HAC (Newey–West, lag 2) and country-cluster bootstrap**

| Indicator | Measure | 2008 | 2024 | Slope/year | OLS SE | OLS p | HAC p | HAC 95% CI | Bootstrap 95% CI |
|---|---|---|---|---|---|---|---|---|---|
| Fatal | CV | 0.501 | 0.481 | −0.00019 | 0.00138 | 0.893 | 0.859 | −0.00228 to 0.00191 | −0.00774 to 0.00762 |
| Fatal | Theil T | 0.1216 | 0.1156 | +0.00002 | 0.00066 | 0.980 | 0.976 | −0.00107 to 0.00111 | −0.00381 to 0.00355 |
| Fatal | log-SD | 0.5477 | 0.5345 | +0.00036 | 0.00207 | 0.863 | 0.842 | −0.00322 to 0.00395 | −0.01157 to 0.01064 |
| Non-fatal | CV | 0.661 | 0.720 | +0.00709 | 0.00144 | 0.0002 | <0.001 | 0.00436 to 0.00983 | −0.00172 to 0.01488 |
| Non-fatal | Theil T | 0.2431 | 0.2653 | +0.00282 | 0.00077 | 0.0023 | <0.001 | 0.00142 to 0.00423 | −0.00257 to 0.00757 |
| Non-fatal | log-SD | 1.0392 | 0.9656 | −0.00474 | 0.00201 | 0.032 | 0.052 | −0.00953 to 0.00005 | −0.01530 to 0.00908 |

Bootstrap intervals are percentile intervals from 2,000 country-cluster resamples (seed 20261223); bootstrap two-sided p values: fatal CV 0.979, fatal Theil 0.945, fatal log-SD 0.905; non-fatal CV 0.112, non-fatal Theil 0.314, non-fatal log-SD 0.447.

**Panel B. Sensitivity of dispersion trends to year exclusion and zero-cell handling (OLS p values)**

| Setting | Fatal CV | Fatal Theil | Non-fatal CV | Non-fatal Theil |
|---|---|---|---|---|
| Main analysis | 0.898 | 0.978 | 0.0002 | 0.0023 |
| Excluding 2020 | 0.955 | 0.974 | 0.0004 | 0.0046 |
| Excluding 2021 | 0.784 | 0.854 | 0.0005 | 0.0055 |
| Excluding 2020–2021 | 0.839 | 0.852 | 0.0012 | 0.0109 |
| Including zero cells | 0.665 | 0.657 | 0.0003 | 0.0049 |

**Panel C. v0.2 sensitivity of dispersion trends: break-flag exclusion and employment weighting (HAC p values)**

| Setting | Fatal CV | Fatal Theil | Fatal log-SD | Non-fatal CV | Non-fatal Theil | Non-fatal log-SD |
|---|---|---|---|---|---|---|
| Excluding break/provisional-flagged country-years (16 years) | 0.499 | 0.524 | 0.743 | <0.001 | 0.002 | 0.130 |
| Excluding flagged country-years outside 2020 (17 years) | 0.552 | 0.529 | 0.597 | <0.001 | 0.001 | 0.155 |
| Employment-weighted (17 years) | 0.030 | 0.240 | 0.763 | 0.071 | 0.091 | 0.828 |

The balanced panel of 28 countries gave fatal CV trend p = 0.320 and log-SD p = 0.139; non-fatal CV trend p = 0.0002 and log-SD p = 0.0044. Panel C trend slopes for the employment-weighted analysis: fatal CV −0.00331 (95% CI −0.00631 to −0.00031), fatal Theil −0.00113, non-fatal CV +0.00338, non-fatal Theil +0.00149.

### Table 3. Theil decomposition of cross-country inequality

**Panel A. Primary: fixed 28-country balanced sample, tertiles defined within the sample by the 2008 rate (low 10, middle 9, high 9 countries)**

| Indicator | Year | Countries, n | Total Theil | Between-group | Within-group | Between share, % |
|---|---|---|---|---|---|---|
| Fatal | 2008 | 28 | 0.1038 | 0.0831 | 0.0208 | 80.0 |
| Fatal | 2024 | 28 | 0.1158 | 0.0242 | 0.0916 | 20.9 |
| Fatal | Annual slope (HAC p) | — | +0.00086 (0.164) | −0.00254 (<0.001) | +0.00339 (<0.001) | — |
| Non-fatal | 2008 | 28 | 0.2429 | 0.1969 | 0.0460 | 81.0 |
| Non-fatal | 2024 | 28 | 0.2628 | 0.1354 | 0.1274 | 51.5 |
| Non-fatal | Annual slope (HAC p) | — | +0.00257 (0.0006) | −0.00303 (<0.001) | +0.00560 (<0.001) | — |

**Panel B. Full cross-section: 29 countries with a 2008 value, tertiles defined in 2008 (tertile sizes fatal 9/9/10; non-fatal 10/8/10)**

| Indicator | Year | Countries, n | Total Theil | Between-group | Within-group | Between share, % |
|---|---|---|---|---|---|---|
| Fatal | 2008 | 29 | 0.1216 | 0.0940 | 0.0276 | 77.3 |
| Fatal | 2024 | 28 | 0.1158 | 0.0225 | 0.0933 | 19.4 |
| Non-fatal | 2008 | 29 | 0.2431 | 0.1924 | 0.0507 | 79.1 |
| Non-fatal | 2024 | 28 | 0.2628 | 0.1338 | 0.1290 | 50.9 |

**Panel C. Auxiliary grouping by EU cohort (EU15 excluding the United Kingdom, n = 14; EU13, n = 13; other countries, n = 4)**

| Indicator | Year | Countries, n | Total Theil | Between-group | Within-group | Between share, % | Between-group trend p |
|---|---|---|---|---|---|---|---|
| Fatal | 2008 | 29 | 0.1216 | 0.0412 | 0.0804 | 33.9 | — |
| Fatal | 2024 | 29 | 0.1156 | 0.0158 | 0.0999 | 13.7 | 0.041 |
| Non-fatal | 2008 | 29 | 0.2431 | 0.0873 | 0.1558 | 35.9 | — |
| Non-fatal | 2024 | 29 | 0.2653 | 0.1162 | 0.1491 | 43.8 | 0.008 |

Panel A: the same 28 countries contribute in every year, so 2008 and 2024 values are on a fixed sample; annual slopes are ordinary least squares over 17 annual values with HAC (Newey–West, lag 2) p values. Panel B: the 2024 values are based on the 28 countries present in both the 2008 and 2024 cross-sections. Panel C: between-group trend p is from the ordinary least squares slope of the between-group component over 17 years. The 2024 total Theil in Panel C is the 29-country cross-sectional value (0.1156 fatal; 0.2653 non-fatal), which differs slightly from the 28-country decomposition samples in Panels A and B.

### Table 4. Baseline tertile trajectories and beta convergence, 2008–2024 (28 countries with both endpoint values)

| Indicator | Baseline tertile | Countries, n | Mean 2008 | Mean 2024 | Change, % | Beta slope (SE) | OLS p | Bootstrap 95% CI |
|---|---|---|---|---|---|---|---|---|
| Fatal | Low | 9 | 1.70 | 1.25 | −26.6 | — | — | — |
| Fatal | Middle | 9 | 3.08 | 1.56 | −49.4 | — | — | — |
| Fatal | High | 10 | 4.83 | 2.08 | −56.9 | — | — | — |
| Fatal | Beta (all 28) | 28 | — | — | — | −0.308 (0.179) | 0.098 | −0.777 to 0.119 |
| Non-fatal | Low | 10 | 485.51 | 415.56 | −14.4 | — | — | — |
| Non-fatal | Middle | 8 | 1,791.73 | 1,042.42 | −41.8 | — | — | — |
| Non-fatal | High | 10 | 2,869.46 | 1,629.52 | −43.2 | — | — | — |
| Non-fatal | Beta (all 28) | 28 | — | — | — | −0.184 (0.086) | 0.043 | −0.310 to −0.051 |

Beta slope is from an ordinary least squares regression of the change in the natural log rate (2024 minus 2008) on the natural log rate in 2008; R² 0.102 (fatal) and 0.149 (non-fatal). Bootstrap 95% CI is a country-level percentile interval (2,000 resamples, seed 20261223); bootstrap two-sided p = 0.165 (fatal) and 0.026 (non-fatal). Leave-one-country-out slope range: fatal −0.440 to −0.149 (most influential France; excluding France −0.149, SE 0.146, p = 0.316); non-fatal −0.200 to −0.148 (excluding France −0.199, SE 0.088, p = 0.033). Employment-weighted beta: fatal −0.368 (SE 0.238, p = 0.133; bootstrap CI −1.329 to 0.378); non-fatal −0.125 (SE 0.067, p = 0.075; bootstrap CI −0.246 to 0.028). Tertile groups were fixed at the 2008 distribution.

### Figure legends

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW fatal and non-fatal occupational injury indicators for 31 countries, 2008–2024 (527 country-year cells per indicator); 515 cells with a published value per indicator; primary cross-sections excluding five zero cells; and the 28-country balanced panel.
- **Figure 2.** Annual cross-country dispersion of reported fatal and non-fatal occupational injury rates, 2008–2024: coefficient of variation, Theil index and log-scale standard deviation, with fitted ordinary least squares trend lines.
- **Figure 3.** Stacked Theil decomposition of cross-country inequality in fatal and non-fatal occupational injury rates into between-group and within-group components by baseline (2008) rate tertile, 2008–2024.
- **Figure 4.** Mean reported rates by baseline tertile group in 2008 and 2024 for fatal and non-fatal occupational injuries, and scatter plot of 2008 log rate against the 2008–2024 change in log rate with the beta regression line (n = 28 countries).

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82.
2. Eurostat. Accidents at work statistics: fatal accidents at work by NACE Rev. 2 activity (hsw_n2_02) and non-fatal accidents at work by NACE Rev. 2 activity and sex (hsw_n2_01), incidence rates per 100,000 workers (unit RT_INC) [online database]. https://ec.europa.eu/eurostat/databrowser/ (accessed December 23, 2026).
3. Merisalu E, Leppälä J, Jakob M, Rautiainen RH (2019) Variation in Eurostat and national statistics of accidents in agriculture. Agronomy Research. DOI: 10.15159/ar.19.190.
4. Lim SS, Yoon JH, Rhie J, Bae SW, Kim J, Won JU (2018) The relationship between free press and under-reporting of non-fatal occupational injuries with data from representative national indicators, 2015: focusing on the lethality rate of occupational injuries among 39 countries. Int J Environ Res Public Health **15**, 2856.
5. Rađenović T (2023) Analysis of the accidents at work in the European Union. Facta Universitatis, Series: Working and Living Environmental Protection, 157–166.
6. Benavides FG, Benach J, Martínez JM, González S (2005) Description of fatal occupational injury rates in five selected European Union countries: Austria, Finland, France, Spain and Sweden. Safety Science **43**, 497–502.
7. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946.
8. Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health **59**, 193–200.
9. Riccò M, Vezzosi L, Balzarini F, Odone A, Signorelli C (2020) Air temperatures and occupational injuries in the construction industries: a report from Northern Italy (2000–2013). Ind Health **58**, 182–192.
10. Park J, Park JS, Jung Y, Na M, Jang J, Lee S, Kim Y (2026) Disparities in work-related fatal injuries between foreign and Korean workers. Ind Health. DOI: 10.2486/indhealth.2026-0087 (Epub ahead of print).
11. Barro RJ, Sala-i-Martin X (1992) Convergence. Journal of Political Economy **100**, 223–251.
12. Sala-i-Martin XX (1996) The classical approach to convergence analysis. The Economic Journal **106**, 1019–1036.
13. Shorrocks AF (1980) The class of additively decomposable inequality measures. Econometrica **48**, 613–625.
14. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
15. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457.
