# Did Carbon Pricing Reduce Emissions? A Staggered Difference-in-Differences Analysis with Robustness Checks

Before inspecting any data, ask whether per capita CO2 fell more after national adoption than in countries without adoption.

## Exposure
Use the first implementation year of a mandatory national tax or ETS as proxied by the first year of sector-fuel coverage (tax or ets equal to 1, identified via tax_id, ets_id or ets_2_id, excluding eu_ets) in WCPD national CO2 files. Mandatory status is inferred from the tax or cap-and-trade classification, not independently verified. Ignore announcements, subnational and purely supranational instruments. Flag repeals and suspensions separately and retain exposure thereafter. The target is adoption history, irrespective of later intensity. EU ETS membership only informs a sensitivity exclusion. Exclude ambiguous country links and countries treated by the first sample year.

## Outcomes and eligibility
Use natural logs of positive OWID CO2 per capita (primary), total CO2 and CO2 per GDP. Exact units and definitions [확인 필요] will be verified against the codebook in the data card before estimation. From 1990 through the latest common year (2022) require a country ISO code, median population at least one million and valid primary outcomes in at least 80% of calendar years. Require an observed adoption-minus-one year and post observation for treated countries.

## Contrasts
Compare changes from year −1 with never adopters within the window. Pool available treated country-years after adoption. Display event times −5 through +10 and jointly test −5 through −2. Cluster by country. Reserve future adopters as controls for sensitivity only. Compare TWFE, GDP adjustment, dropping each adopter, crisis and pandemic omissions, EU exclusions and alternative outcomes. Shuffle timing 500 times with seed 31415 and advance dates 3–5 years using only pre-adoption outcomes for fake exposure.

## Interpretation
A causal reading would require parallel untreated trends, no anticipation, stable measurement and no cross-border spillovers. Policy selection may respond to emissions trajectories. Overlapping EU ETS and domestic taxes, energy shocks, the 2008–09 financial crisis and COVID in 2020 may differentially move outcomes. Lead tests have limited power. Estimates describe conditional associations and cannot isolate instruments or establish causality.

## Validation
In a noiseless staggered panel with additive country and year effects and a 5% reduction require absolute error below 0.000001 log points relative to log(0.95). Report TWFE on identical observations.

## Deviations
Before any estimation, the unavailable World Bank workbook (about page HTTP 404) prompted a switch to WCPD v2025.0.0 by request. National files span 1989–2022, shortening the 1990–2025 OWID window to 1990–2022. First observed coverage proxies implementation. A loss of coverage flags possible interruptions only. No outcome estimates informed this change.

### 2026-12-20 UTC — post-hoc, added after seeing main results

All additions below are exploratory. The primary estimator, sample, weights and recovery tolerance remain unchanged.

- Report leads separately, annotate Fig2 and put the joint rejection first in both summaries because the groups diverged before recorded adoption.
- Fit separate cohort linear trends with a post indicator and check sensitivity to a fixed relative drift because long horizons can amplify small differences. Check HonestDiD availability before adding pre-trend extrapolation.
- Compare log population, per-person and total contrasts, plot Fig6 and test the log identity because the total contrast was larger.
- Tabulate adopter histories and flag outer deciles of pre-period levels and growth. Check Fig4 against every omission to assess composition and influence.
- Audit data tracking and clarify conflicting terms to limit redistribution. Check synthetic recovery and rerun in a clean environment to guard against changes to the primary results.
