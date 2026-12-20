# Did Carbon Pricing Reduce Emissions? A Staggered Difference-in-Differences Analysis with Robustness Checks

Before inspecting any data, ask whether per capita CO2 fell more after national adoption than in countries without adoption.

## Exposure
Use the first implementation year of a mandatory national tax or ETS reported by the World Bank dashboard. Ignore announcements, subnational and purely supranational instruments. Flag repeals and suspensions separately and retain exposure thereafter. The target is adoption history, irrespective of later intensity. EU ETS membership only informs a sensitivity exclusion. Exclude ambiguous country links and countries treated by the first sample year.

## Outcomes and eligibility
Use natural logs of positive OWID CO2 per capita (primary), total CO2 and CO2 per GDP. Exact units and definitions [확인 필요] will be verified against the codebook in the data card before estimation. From 1990 through the latest primary observation require a country ISO code, median population at least one million and valid primary outcomes in at least 80% of calendar years. Require an observed adoption-minus-one year and post observation for treated countries.

## Contrasts
Compare changes from year −1 with never adopters within the window. Pool available treated country-years after adoption. Display event times −5 through +10 and jointly test −5 through −2. Cluster by country. Reserve future adopters as controls for sensitivity only. Compare TWFE, GDP adjustment, dropping each adopter, crisis and pandemic omissions, EU exclusions and alternative outcomes. Shuffle timing 500 times with seed 31415 and advance dates 3–5 years using only pre-adoption outcomes for fake exposure.

## Interpretation
A causal reading would require parallel untreated trends, no anticipation, stable measurement and no cross-border spillovers. Policy selection may respond to emissions trajectories. Overlapping EU ETS and domestic taxes, energy shocks, the 2008–09 financial crisis and COVID in 2020 may differentially move outcomes. Lead tests have limited power. Estimates describe conditional associations and cannot isolate instruments or establish causality.

## Validation
In a noiseless staggered panel with additive country and year effects and a 5% reduction require absolute error below 0.000001 log points relative to log(0.95). Report TWFE on identical observations.

## Deviations
None.
