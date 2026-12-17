from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent / "data"
COUNTRIES = {"DE": "Germany", "ES": "Spain", "IT": "Italy"}
SURVEY_COUNTRIES = {**COUNTRIES, "EU_V": "EU estimate", "AT": "Austria",
                    "BE": "Belgium", "FI": "Finland"}
SOURCES = {
    "crim_hom_vage": (["freq", "iccs", "age", "sex", "unit", "geo"],
        ["estat_crim_hom_vage (1) copy.tsv.gz"]),
    "gbv_ch_age": (["freq", "age", "unit", "geo"],
        ["estat_gbv_ch_age copy.tsv.gz"]),
    "crim_thb_vsage": (["freq", "sex", "age", "unit", "geo"],
        ["GZip archive.gz", "estat_crim_thb_vsage (1).tsv.gz"]),
    "crim_thb_expsxa": (["freq", "iccs", "sex", "age", "unit", "geo"],
        ["estat_crim_thb_expsxa copy.tsv.gz"]),
}
OFFENCES = {"Intentional homicide": "ICCS0101", "Sexual exploitation": "ICCS0302"}
FORMS = {"Sexual exploitation": "ICCS02041", "Forced labour or services": "ICCS02042"}
SEX = {"Total": "T", "Girls": "F", "Boys": "M"}


def load_data(code):
    columns, alternatives = SOURCES[code]
    paths = [DATA / name for name in
             [f"estat_{code}.tsv.gz", f"estat_{code}.tsv", *alternatives]]
    for path in paths:
        if path.exists():
            raw = pd.read_csv(path, sep="\t", dtype=str)
            header = raw.columns[0].split("\\")[0].split(",")
            if header != columns:
                raise ValueError(f"{path.name} has an unexpected Eurostat header for {code}.")
            keys = raw.iloc[:, 0].str.split(",", expand=True)
            keys.columns = columns
            wide = raw.iloc[:, 1:].copy()
            wide.columns = wide.columns.str.strip()
            frame = keys.join(wide).melt(id_vars=columns, var_name="year", value_name="source")
            frame["year"] = frame.year.astype(int)
            parts = frame.source.str.extract(r"^\s*(:|\d+(?:\.\d+)?)\s*([a-zA-Z@ ]*)\s*$")
            if parts[0].isna().any():
                raise ValueError(f"Unrecognized data value in {path.name}.")
            frame["value"] = pd.to_numeric(parts[0], errors="coerce")
            frame["flag"] = parts[1].fillna("").str.strip()
            if frame.duplicated([*columns, "year"]).any():
                raise ValueError(f"Duplicate observation in {path.name}.")
            frame["country"] = frame.geo.map({**SURVEY_COUNTRIES}).fillna(frame.geo)
            return frame
    raise FileNotFoundError(f"Missing Eurostat data: estat_{code}.tsv.gz")


def common_comparison(data, geos):
    configs = [
        ("Intentional homicide", "crim_hom_vage", "ICCS0101"),
        ("Sexual exploitation (crime records)", "crim_hom_vage", "ICCS0302"),
        ("All registered child trafficking", "crim_thb_vsage", None),
        ("Trafficking for sexual exploitation", "crim_thb_expsxa", "ICCS02041"),
        ("Trafficking for forced labour", "crim_thb_expsxa", "ICCS02042"),
    ]
    rows = []
    for label, code, offence in configs:
        d = data[code]
        d = d[d.geo.isin(geos) & d.age.eq("Y_LT18") & d.sex.eq("T") & d.unit.eq("NR") & d.year.between(2018, 2023)]
        if offence:
            d = d[d.iccs.eq(offence)]
        d = d.set_index(["geo", "year"]).value.reindex(pd.MultiIndex.from_product([geos, range(2018, 2024)], names=["geo", "year"]))
        earlier = d[d.index.get_level_values("year") <= 2020].sum(min_count=3*len(geos))
        later = d[d.index.get_level_values("year") >= 2021].sum(min_count=3*len(geos))
        rows.append({"Indicator": label, "2018–2020": earlier, "2021–2023": later,
                     "Change (%)": (later / earlier - 1)*100 if pd.notna(earlier) and earlier > 0 else None})
    return pd.DataFrame(rows)


def main():
    import streamlit as st

    st.set_page_config(page_title="Violence against children in Europe", layout="wide")
    st.title("Violence against children in Europe")
    st.caption("Tools of Data Science · Eurostat · Germany, Spain and Italy")
    try:
        read = st.cache_data(load_data)
        data = {code: read(code) for code in SOURCES}
    except (OSError, ValueError) as error:
        st.error(str(error))
        st.stop()
    page = st.sidebar.radio("Dataset", ["Overview", "Homicide and exploitation",
        "Trafficking by age and sex", "Trafficking by exploitation type", "Childhood violence survey"])

    if page == "Overview":
        st.subheader("Common-period comparison")
        selection = st.multiselect("Countries", list(COUNTRIES.values()), default=list(COUNTRIES.values()))
        if not selection:
            st.info("Select at least one country.")
            st.stop()
        geos = [code for code, name in COUNTRIES.items() if name in selection]
        table = common_comparison(data, geos)
        cols = st.columns(2)
        cols[0].metric("Recorded homicide victims · 2021–2023", f"{table.iloc[0,2]:,.0f}" if pd.notna(table.iloc[0,2]) else "Unavailable", f"{table.iloc[0,3]:+.1f}%" if pd.notna(table.iloc[0,3]) else None, delta_color="off")
        cols[1].metric("Registered child trafficking · 2021–2023", f"{table.iloc[2,2]:,.0f}" if pd.notna(table.iloc[2,2]) else "Unavailable", f"{table.iloc[2,3]:+.1f}%" if pd.notna(table.iloc[2,3]) else None, delta_color="off")
        st.dataframe(table.round(1), hide_index=True)
        st.bar_chart(table.set_index("Indicator")["Change (%)"], horizontal=True)
        st.caption("Change from 2018–2020 to 2021–2023, %. Each indicator uses its own denominator. Counts describe registered victims and must not be added across overlapping indicators.")
        st.download_button("Download comparison CSV", table.to_csv(index=False), "period_comparison.csv", "text/csv")
        st.markdown("[Read the integrated report](https://github.com/gwenuu/violence-against-children-eu/blob/main/report.md)")

    elif page == "Childhood violence survey":
        st.subheader("Survey-reported childhood sexual violence, 2021")
        st.write("The age groups refer to adult women at the time of the survey.")
        options = {"18–74 (all respondents)": "Y18-74", "18–29": "Y18-29",
                   "30–44": "Y30-44", "45–64": "Y45-64", "65–74": "Y65-74"}
        age = st.selectbox("Age at survey", list(options))
        chosen = st.multiselect("Country or reference", list(SURVEY_COUNTRIES.values()),
                                 default=list(SURVEY_COUNTRIES.values())[:4])
        geos = [geo for geo, name in SURVEY_COUNTRIES.items() if name in chosen]
        d = data["gbv_ch_age"]
        s = d[d.age.eq(options[age]) & d.unit.eq("PC")].set_index("geo")[["value", "flag"]].reindex(geos)
        s["Country"] = s.index.map(SURVEY_COUNTRIES)
        eu = d[d.age.eq(options[age]) & d.geo.eq("EU_V")].value.iloc[0]
        s["Gap vs EU (percentage points)"] = s.value - eu
        s = s.rename(columns={"value": "Survey estimate (%)", "flag": "Eurostat flag"})
        if s["Survey estimate (%)"].notna().any():
            st.bar_chart(s.dropna(subset=["Survey estimate (%)"]).set_index("Country")["Survey estimate (%)"])
        else:
            st.info("No published survey estimates for this selection.")
        st.dataframe(s[["Country", "Survey estimate (%)", "Eurostat flag", "Gap vs EU (percentage points)"]].round(1), hide_index=True)
        st.caption("u = low reliability; e = estimated. Missing observations are left blank. Italy has no observations in this extract. The survey is one wave, not an annual time series.")
        st.download_button("Download survey selection", s.to_csv(index=False), "survey.csv", "text/csv")

    else:
        config = {
            "Homicide and exploitation": "crim_hom_vage",
            "Trafficking by age and sex": "crim_thb_vsage",
            "Trafficking by exploitation type": "crim_thb_expsxa",
        }
        code = config[page]
        st.subheader(page)
        controls = st.columns(3)
        country = controls[0].selectbox("Country", list(COUNTRIES.values()))
        sex = controls[1].selectbox("Sex of victim", list(SEX))
        indicator = None
        unit = "NR"
        if code == "crim_hom_vage":
            indicator = controls[2].selectbox("Offence", list(OFFENCES))
            unit = "NR" if st.radio("Measure", ["Count", "Published rate per 100,000"], horizontal=True) == "Count" else "P_HTHAB"
        elif code == "crim_thb_expsxa":
            indicator = controls[2].selectbox("Exploitation type", list(FORMS))
        else:
            controls[2].selectbox("Age group", ["Under 18"], disabled=True)
        y0, y1 = st.slider("Observation years", 2016, 2024, (2017, 2023))
        d = data[code]
        s = d[d.country.eq(country) & d.sex.eq(SEX[sex]) & d.age.eq("Y_LT18") &
              d.unit.eq(unit) & d.year.between(y0, y1)].copy()
        if indicator:
            s = s[s.iccs.eq((OFFENCES if code == "crim_hom_vage" else FORMS)[indicator])]
        s = s.set_index("year")[["value", "flag"]].reindex(range(y0, y1 + 1))
        s.index.name = "Year"
        measure = "Registered victims" if unit == "NR" else "Published rate per 100,000"
        s = s.rename(columns={"value": measure, "flag": "Eurostat flag"})
        if s[measure].notna().any():
            st.line_chart(s[[measure]])
        else:
            st.info("No published values for this selection.")
        st.dataframe(s, width="stretch")
        if code == "crim_thb_vsage":
            all_ages = d[d.country.eq(country) & d.sex.eq(SEX[sex]) & d.age.eq("TOTAL") & d.unit.eq("NR")].set_index("year").value
            share = (100 * s[measure] / all_ages.where(all_ages > 0)).reindex(s.index)
            st.subheader("Children as a share of all registered victims (%)")
            st.line_chart(share.rename("Share (%)"))
            st.caption("Denominator: all-age registered victims of the selected sex. Unknown-age or unknown-sex breakdowns can differ from totals.")
        st.download_button("Download selection CSV", s.to_csv(), f"{code}_selection.csv", "text/csv")
        st.caption(f"Source: Eurostat {code}. Missing values are not zeros; reporting and recording practices can affect trends. Exploitation forms may overlap.")

    st.sidebar.caption("Source: Eurostat. The four datasets use different measures and populations.")


if __name__ == "__main__":
    main()
