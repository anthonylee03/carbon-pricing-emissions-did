# Did Carbon Pricing Reduce Emissions? A Staggered Difference-in-Differences Analysis with Robustness Checks

## Data sources
[Our World in Data CO2](https://github.com/owid/co2-data) (CC BY 4.0, check underlying provider terms) and [World Carbon Pricing Database](https://github.com/g-dolphin/WorldCarbonPricingDatabase/releases/tag/v2025.0.0). The release LICENSE specifies CC BY-NC-SA 4.0 and its README specifies CC BY-NC-ND 4.0. Clarify terms before reuse. MIT covers project code only.

Dolphin, G., Xiahou, Q. (2022). World carbon pricing database: sources and methods. Scientific Data 9, 573. https://doi.org/10.1038/s41597-022-01659-x

## Research question and findings

Did CO2 emissions per person decline more after national carbon pricing than in countries without recorded adoption? Under this design, adoption was associated with a 19.0% lower relative geometric mean. **The groups were already diverging before adoption**, limiting causal interpretation.

| Model | Log points | Country-clustered 95% interval |
|---|---:|---:|
| Group-time ATT | −0.211 | −0.303 to −0.119 |
| Two-way fixed effects | −0.310 | −0.416 to −0.204 |

![Event study with confidence intervals showing pre-adoption divergence](outputs/figures/Fig2.png)

The 1990–2022 sample spans 151 countries, 27 adopters and 17 cohorts. Group-time contrasts compare changes since the last pre-adoption year to changes in 124 never adopters. Pooling weights each exposed observation equally. First national tax or ETS coverage remains coded on after gaps. Subnational schemes and EU ETS alone do not trigger treatment.

The four leads jointly differ from zero under the model (p = 0.000263). Even fictitious earlier dates were associated with negative changes. Under individual adopter exclusions the estimate ranged from −0.227 to −0.181. Excluding EU ETS countries gave −0.188. The total-emissions specification gave −0.340 for a different outcome. Policy selection, overlapping shocks, uncertain legal status and small cohorts limit inference.

See the [memo](docs/findings_memo.md), [design and source change](docs/design.md), [methods](docs/methodology.md), [data card](data/DATA_CARD.md), [specifications](outputs/tables/robustness.csv) and [exclusions](outputs/tables/sample_exclusions.csv).

## Reproduction

Tested with Python 3.12 on Linux. From the repository root, a fresh clone needs one online download because raw files are ignored.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python run_all.py --download
```

With the existing raw snapshot, run offline using the following command.

```bash
python run_all.py
```

Only src/00_download_data.py accesses online data. A refresh replaces the local snapshot and manifest. Compare hashes to the committed data card before interpreting changes. The pipeline rebuilds the panel, estimates, sensitivity checks, five figures and synthetic recovery table. Synthetic tests require no raw files. On the constant −5% simulation both estimators recovered the target within 0.000001 log points. The dynamic test checks a case with different weighting. Project code is MIT licensed. Check source permissions before distributing derived data.
