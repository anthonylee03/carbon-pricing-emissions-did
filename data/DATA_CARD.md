# Data card

Download only via src/00_download_data.py. Access dates use the workspace UTC clock. SHA-256 fingerprints below identify the original snapshot. Live OWID and repository metadata can change.

OWID codebook (https://github.com/owid/co2-data/blob/master/owid-co2-codebook.csv) defines co2_per_capita in tonnes per person from fossil fuels and industry, co2 in million tonnes and co2_per_gdp in kg per 2011 international dollar, excluding land-use change. Population counts people. GDP uses inflation and purchasing-power adjusted 2011 international dollars. Use positive values for logs.

WCPD v2025.0.0 by Dolphin & Xiahou (citation in README). The release LICENSE and README disagree. 논문 본문 기준 CC0, 공식 릴리스 표기와 불일치 [확인 필요] (paper designation supplied by the researcher). No raw redistribution. The 201 national jurisdiction files under _dataset/data/CO2/national span 1989–2022. Jurisdiction is territorial and does not guarantee sovereignty. Sector and fuel flags measure coverage, not legal status or stringency. There is no direct termination or mandatory flag. Missing scheme metadata and short spells may affect timing. EU exposure is read from eu_ets. No dashboard inputs.

## Snapshot

- [repository.html](https://github.com/g-dolphin/WorldCarbonPricingDatabase) · 2026-12-20 · Repository metadata [확인 필요] · `e4fe0a2c839e1b2bcff3af2f38423913b4638b1fc13d3fb65fd2837ff58d9f48`

- [releases.json](https://api.github.com/repos/g-dolphin/WorldCarbonPricingDatabase/releases) · 2026-12-20 · Repository metadata [확인 필요] · `98c4bf063a3dea72f101ead8b04d8d4bb5b99bdffaa75612b4d05a4d8a6b26f3`

- [tree.json](https://api.github.com/repos/g-dolphin/WorldCarbonPricingDatabase/git/trees/v2025.0.0?recursive=1) · 2026-12-20 · Repository metadata [확인 필요] · `d96ce60a811e77383d9583b5781e13b9399a1c6e1ae704e5fefc18d92cf6b38e`

- [LICENSE](https://raw.githubusercontent.com/g-dolphin/WorldCarbonPricingDatabase/v2025.0.0/LICENSE) · 2026-12-20 · Repository metadata [확인 필요] · `f063c65d8051d8c22a523d1e14e53aa12eef85626d9c189d8efe711c9671c20d`

- [README.md](https://raw.githubusercontent.com/g-dolphin/WorldCarbonPricingDatabase/v2025.0.0/README.md) · 2026-12-20 · Repository metadata [확인 필요] · `10d001cccefda097b19042e013e36774dc26f29d53391d1090783902c1fa7768`

- [wcpd.zip](https://api.github.com/repos/g-dolphin/WorldCarbonPricingDatabase/zipball/v2025.0.0) · 2026-12-20 · LICENSE CC BY-NC-SA 4.0 / README CC BY-NC-ND 4.0 [확인 필요] · `190b800f2ae18edbe5a22744ef150cba54e977b58f08d9e1cf58422c8ec9c426`

- [owid-co2-codebook.csv](https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-codebook.csv) · 2026-12-20 · CC BY 4.0 · `4cc6aa95fb0cae185227c4729b896540230d6773fdc34f154f3f2f9ce955d496`

- [owid-co2-data.csv](https://owid-public.owid.io/data/co2/owid-co2-data.csv) · 2026-12-20 · CC BY 4.0 · `377bd643aeeefe1eebf4913a81babf588fc8bd66d5c806905b32d94ee9334697`

## WCPD column audit

| Fields | Use |
|---|---|
| jurisdiction, year, ipcc_code, Product | Territory, year, sector, fuel. The national directory identifies the jurisdiction level. |
| tax, ets | Binary coverage indicators. Check against scheme IDs before aggregation. |
| tax_id, ets_id, ets_2_id | Scheme identifiers. The second ETS identifier is empty in this national extract. |
| tax_rate_excl_ex_clcu, tax_ex_rate, tax_rate_incl_ex_clcu, tax_curr_code | Rate and currency fields, unused for timing. |
| ets_price, ets_curr_code, ets_2_price, ets_2_curr_code | Price and currency fields, unused for timing. |

The auxiliary scheme_description.csv includes implementation_year with gaps. The analysis uses annual coverage consistently. A first absent year appears for Australia (2015), Germany (2022), Kazakhstan (2016) and Ukraine (2015). These flags may reflect reporting gaps. The last year gives no evidence about subsequent resumption.

The sample starts from WCPD national jurisdictions. OWID-only entities cannot safely be classified as unexposed. Kosovo, Western Sahara and Puerto Rico lacked a matching nonmissing OWID ISO in the country pool. The territorial correspondence of West Bank and Gaza was left unresolved. Keep the checked mapping fixed when refreshing sources.
