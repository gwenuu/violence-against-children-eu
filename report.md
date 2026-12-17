# Violence Against Children in Europe: Patterns and Measurement Gaps

Tools of Data Science workshop · 17 December 2026

## Research question and data

How did patterns of recorded violence and exploitation affecting children evolve in Germany, Spain and Italy, and how sensitive are the findings to the choice of measure, country and time period?

We used four Eurostat datasets covering homicide and sexual exploitation, childhood sexual violence reported by adult women, registered trafficking victims by age and sex, and trafficking victims by exploitation form.

We cleaned the original TSV files, converted annual observations to long format, retained missing values and reliability flags, and selected age groups and units appropriate to each indicator. Under-18 administrative records were analyzed by country, sex and offence. The survey uses the respondent's adult age and is considered separately. The individual notebooks use their available years. For a common comparison of administrative indicators, we selected 2018–2020 and 2021–2023, two equal windows with complete total observations for the three countries.

## Results across the four datasets

| Recorded victims in the three countries | 2018–2020 | 2021–2023 | Change |
|---|---:|---:|---:|
| Intentional homicide | 343 | 343 | 0.0% |
| Sexual exploitation (crime records) | 17,490 | 19,875 | +13.6% |
| All registered child trafficking victims | 1,368 | 1,154 | −15.6% |
| Trafficking for sexual exploitation | 362 | 851 | +135.1% |
| Trafficking for forced labour or services | 40 | 42 | +5.0% |

Counts are totals over three years. Change is (later total − earlier total) / earlier total × 100. Separate indicators may overlap and must not be added.

### Recorded homicide and exploitation

Homicide counts were stable across the two periods, although annual values varied. Recorded sexual exploitation rose by 13.6%. The change is concentrated in Germany, where counts rose from 11,855 to 14,852. Without Germany, the combined change for Spain and Italy was −10.9%. The mean annual published rate increased in Germany and fell in Italy and Spain. Girls represented 74.9% of recorded exploitation victims across the three countries in 2017–2023.

### Registered child trafficking and its forms

The total number of registered child trafficking victims fell from 1,368 to 1,154, while the sexual exploitation form increased from 362 to 851. Germany contributed most of the latter increase (208 to 596); Italy rose from 140 to 248 and Spain fell from 14 to 7. These counts describe the form recorded in the trafficking data, rather than all sexual exploitation offences. The pattern is worth investigating further but does not establish a change in actual incidence.

Italy illustrates sensitivity to a single year. Its trafficking-for-sexual-exploitation counts were 57, 39 and 234 in 2019–2021. Mean annual count was 110 and median 57. Total child trafficking registrations in Italy fell from 265 in 2021 to 69 in 2022, while all-age registrations rose from 757 to 2,146. The proportion of registered victims who were children consequently fell from 35.0% to 3.2%. Both numerator and denominator matter.

### Survey-reported childhood sexual violence

In the 2021 EU-GBV survey, 5.1% of women aged 18–74 in Germany and 6.8% in Spain reported sexual violence during childhood, compared with the estimated EU figure of 6.6%. Italy has no observations in this extract. The survey notebook additionally compares countries with available age-band estimates: among women aged 18–29, Finland's estimate was 14.6% versus an estimated EU value of 6.2%.

The survey measures reported experiences among adult respondents, not current child victim registration counts. Its age cohorts and one survey wave cannot be used to construct an annual trend, and low-reliability estimates are flagged.

## Limitations and conclusion

Legal definitions, reporting, detection and recording systems influence the administrative statistics. Changing registered counts may reflect changes in those systems as well as changes in occurrence. Annual observations accumulated over time may include repeat individuals, and trafficking victims may have more than one recorded exploitation form. Published totals and sex or age breakdowns can differ; the notebooks use the published totals and retain discrepancies. Small denominators can produce large index changes. The three countries do not represent the EU as a whole; no causal conclusions are drawn.

The analysis highlights a divergence between the decline in total registered trafficking and the rise in its recorded sexual exploitation category. Country-level results and sensitivity tests reveal patterns hidden by pooled counts. A reproducible interactive dashboard accompanies the four notebooks and permits queries by country, year, indicator and demographics while keeping the survey and administrative measures separate.

## Sources

- Eurostat [crim_hom_vage](https://doi.org/10.2908/crim_hom_vage)
- Eurostat [gbv_ch_age](https://doi.org/10.2908/gbv_ch_age)
- Eurostat [crim_thb_vsage](https://doi.org/10.2908/crim_thb_vsage)
- Eurostat [crim_thb_expsxa](https://doi.org/10.2908/crim_thb_expsxa)
- [Eurostat crime statistics — data interpretation](https://ec.europa.eu/eurostat/en/web/crime/information-data)
- [Eurostat trafficking methodology](https://ec.europa.eu/eurostat/cache/metadata/en/crim_thb_esms.htm)
