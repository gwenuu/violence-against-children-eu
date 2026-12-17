# Violence Against Children in Europe

**By Matija Stojiljkovic, Rina Fetiu , Ariadna Cornouhova, Danylo Krot -> Team(Tomato)

Analysis of recorded violence, sexual exploitation and human trafficking affecting children in Germany, Spain and Italy using four Eurostat datasets. We examine annual trends, age and sex breakdowns, and how the selection of countries and comparison periods affects the results.

## Run the dashboard

```bash
pip install -r requirements.txt
streamlit run app.py
```

The dashboard reads the original Eurostat files from `data/`. It provides country and indicator filters, annual charts, a common-period comparison, survey estimates and CSV downloads. No generated data or API account is needed.

## Analysis notebooks

| Dataset | Notebook |
|---|---|
| [crim_hom_vage](https://doi.org/10.2908/crim_hom_vage) — homicide and sexual exploitation | [Analysis](notebooks/crim_hom_vage.ipynb) |
| [gbv_ch_age](https://doi.org/10.2908/gbv_ch_age) — survey-reported childhood sexual violence | [Analysis](notebooks/Childhood_violence_pandas.ipynb) |
| [crim_thb_vsage](https://doi.org/10.2908/crim_thb_vsage) — trafficking by age and sex | [Analysis](notebooks/Trafficking_age_sex_pandas.ipynb) |
| [crim_thb_expsxa](https://doi.org/10.2908/crim_thb_expsxa) — trafficking by exploitation type | [Analysis](notebooks/Child_trafficking_Stats.ipynb) |

Run `jupyter lab` from the repository root and execute the notebooks. Outputs are included in the notebooks; CSV and PNG exports are generated in `outputs/` and do not need to be committed.

## Main findings

Across the three countries, registered child trafficking decreased by 15.6% between 2018–2020 and 2021–2023. Trafficking for sexual exploitation increased by 135.1% over the same windows. These indicators describe registered victims in overlapping categories, not a sum of distinct individuals.

Recorded homicide totals were unchanged. Recorded sexual exploitation in the crime statistics increased by 13.6%; excluding Germany reverses this change to −10.9%. Read the [combined report](report.md) for all results and interpretation.

## Data scope and limitations

The individual notebooks retain their available years. The dashboard uses 2018–2020 and 2021–2023 for comparisons across the three annual datasets. The survey is from the 2021 wave of EU-GBV and covers adult women's recollections of childhood; percentages are analyzed separately. Italy has no survey observations in the supplied extract.

Missing observations are preserved. Reporting, crime definitions and recording practices affect administrative counts. See [Eurostat's guidance on crime statistics](https://ec.europa.eu/eurostat/en/web/crime/information-data).

The original source filenames in `data/` are supported, including the trafficking age/sex file currently named `GZip archive.gz`. The app checks its header; the preferred name is `estat_crim_thb_vsage.tsv.gz`.
