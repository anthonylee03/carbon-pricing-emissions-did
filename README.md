# Did Carbon Pricing Reduce Emissions? A Staggered Difference-in-Differences Analysis with Robustness Checks

## Research question and findings

**The joint pre-trend test rejects parallel pre-trends under this specification (p = 0.000263). The estimates describe associations and cannot be interpreted as causal effects.**

Did emissions per person decline more in adopting countries? Under the primary specification, adoption was associated with a 19.0% lower relative geometric mean.

| Model | Log points | Country-clustered 95% interval |
|---|---:|---:|
| Group-time ATT | −0.211 | −0.303 to −0.119 |
| Two-way fixed effects | −0.310 | −0.416 to −0.204 |

![Event study with confidence intervals showing pre-adoption divergence](outputs/figures/Fig2.png)

The 1990–2022 sample spans 151 countries, 27 adopters and 17 cohorts. Group-time contrasts compare changes since the last pre-adoption year to changes in 124 never adopters. Pooling weights each exposed observation equally. First national tax or ETS coverage remains coded on after gaps. Subnational schemes and EU ETS alone do not trigger treatment.

The four leads jointly differ from zero under the model (p = 0.000263). Even fictitious earlier dates were associated with negative changes. Under individual adopter exclusions the estimate ranged from −0.227 to −0.181. Excluding EU ETS countries gave −0.188. The total-emissions specification gave −0.340 for a different outcome. Policy selection, overlapping shocks, uncertain legal status and small cohorts limit inference.

See the [memo](docs/findings_memo.md), [design and source change](docs/design.md), [methods](docs/methodology.md), [data card](data/DATA_CARD.md), [specifications](outputs/tables/robustness.csv) and [exclusions](outputs/tables/sample_exclusions.csv).

## Exploratory diagnostics added after seeing the main results

The [four leads](outputs/tables/pretrends.csv) declined from +0.100 to +0.010 log points before adoption. Under [cohort-specific linear trends](outputs/tables/trend_sensitivity.csv) the estimate was +0.056 (95% interval −0.060 to +0.172). [Pre-trend extrapolation](outputs/tables/extrapolation.csv) gave +0.038 (−0.084 to +0.160). Neither interval rules out zero.

Under the same weighting, [population](outputs/tables/decomposition.csv) contributed −0.128 log points to the total contrast. See [population indices](outputs/figures/Fig6.png), [adopter histories](outputs/tables/adopters.csv) and [all country omissions](outputs/figures/Fig4.png). Ten of 25 estimable pre-adoption country slopes were negative. Two adopters had only one pre-year.

## Data sources
[Our World in Data CO2](https://github.com/owid/co2-data) (CC BY 4.0, check underlying provider terms) and [World Carbon Pricing Database](https://github.com/g-dolphin/WorldCarbonPricingDatabase/releases/tag/v2025.0.0). The release LICENSE specifies CC BY-NC-SA 4.0 and its README specifies CC BY-NC-ND 4.0. The paper reports CC0 according to the researcher. This conflicts with the release and requires verification. MIT covers project code only.

Dolphin, G., Xiahou, Q. (2022). World carbon pricing database: sources and methods. Scientific Data 9, 573. https://doi.org/10.1038/s41597-022-01659-x

Raw and processed datasets are excluded from this repository. The download script retrieves the sources and the panel builder reconstructs the analysis data locally.

Rebuild order (00 → 01) — `src/00_download_data.py` → `src/01_build_panel.py`. If downloads fail, restore the files listed in [the manifest](data/raw_manifest.json) to `data/raw/`, verify their SHA-256 hashes and resume at 01.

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

Only src/00_download_data.py accesses online data. A refresh replaces the local snapshot and manifest. Compare hashes to the committed data card before interpreting changes. The pipeline rebuilds the panel, estimates, sensitivity checks, six figures and synthetic recovery table. Synthetic tests require no raw files. On the constant −5% simulation both estimators recovered the target within 0.000001 log points. The dynamic test checks a case with different weighting. Project code is MIT licensed. Check source permissions before distributing derived data.
