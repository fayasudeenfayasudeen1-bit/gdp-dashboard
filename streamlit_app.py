"""Interactive GDP dashboard using the bundled World Bank sample dataset."""
from pathlib import Path

import pandas as pd
import streamlit as st

from gdp_utils import calculate_growth, prepare_gdp_data

DATA_FILE = Path(__file__).resolve().parent / "data" / "gdp_data.csv"


@st.cache_data(show_spinner="Loading GDP dataset...")
def load_gdp_data(path: str = str(DATA_FILE)) -> pd.DataFrame:
    """Read and reshape the local dataset; cache the result between reruns."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(
            f"GDP dataset not found at {file_path}. Ensure data/gdp_data.csv is present."
        )
    return prepare_gdp_data(pd.read_csv(file_path))


st.set_page_config(page_title="Global GDP Explorer", page_icon="🌍", layout="wide")
st.title("🌍 Global GDP Explorer")
st.caption(
    "Explore country-level gross domestic product over time using the bundled "
    "World Bank dataset. Values are in current US dollars."
)
st.info(
    "Data coverage in this repository ends in 2022. Missing country-year values "
    "are shown as unavailable rather than estimated."
)

try:
    gdp_df = load_gdp_data()
except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
    st.error(f"Unable to load the GDP dataset: {error}")
    st.stop()

if gdp_df.empty or gdp_df["GDP"].notna().sum() == 0:
    st.error("The GDP dataset does not contain usable GDP observations.")
    st.stop()

min_year = int(gdp_df["Year"].min())
max_year = int(gdp_df["Year"].max())
if min_year == max_year:
    selected_years = (min_year, max_year)
    st.caption(f"Available year: {min_year}")
else:
    selected_years = st.slider(
        "Select year range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
    )

country_columns = ["Country Code"]
if "Country Name" in gdp_df.columns:
    country_columns.insert(0, "Country Name")
country_labels = (
    gdp_df[country_columns]
    .drop_duplicates()
    .sort_values("Country Code")
)
if "Country Name" in country_labels.columns:
    country_labels["label"] = (
        country_labels["Country Name"].fillna(country_labels["Country Code"])
        + " (" + country_labels["Country Code"] + ")"
    )
else:
    country_labels["label"] = country_labels["Country Code"]

label_to_code = dict(zip(country_labels["label"], country_labels["Country Code"]))
default_codes = ["DEU", "FRA", "GBR", "BRA", "MEX", "JPN"]
default_labels = [
    label for label, code in label_to_code.items() if code in default_codes
]
selected_labels = st.multiselect(
    "Choose countries or economies",
    options=list(label_to_code),
    default=default_labels[:6],
)
selected_codes = [label_to_code[label] for label in selected_labels]

filtered = gdp_df[
    gdp_df["Country Code"].isin(selected_codes)
    & gdp_df["Year"].between(selected_years[0], selected_years[1])
].dropna(subset=["GDP"])

st.subheader("GDP over time")
if filtered.empty:
    st.warning("No GDP observations match these filters. Select another country or year range.")
else:
    chart_data = filtered.pivot(index="Year", columns="Country Code", values="GDP")
    st.line_chart(chart_data, use_container_width=True, y_label="GDP (current US$)")

st.subheader(f"Latest available GDP within selected range ({selected_years[1]})")
if not selected_codes:
    st.info("Choose at least one country to display its GDP summary.")
else:
    summary = []
    for code in selected_codes:
        country_rows = gdp_df[gdp_df["Country Code"] == code].sort_values("Year")
        period_rows = country_rows[
            (country_rows["Year"] >= selected_years[0])
            & (country_rows["Year"] <= selected_years[1])
        ].dropna(subset=["GDP"])
        if period_rows.empty:
            summary.append({
                "Country": code,
                "Latest year": "N/A",
                "GDP (US$)": "N/A",
                "Growth across selected period": "N/A",
            })
            continue
        first_value = period_rows.iloc[0]["GDP"]
        last_value = period_rows.iloc[-1]["GDP"]
        growth = calculate_growth(first_value, last_value)
        summary.append({
            "Country": code,
            "Latest year": int(period_rows.iloc[-1]["Year"]),
            "GDP (US$)": f"${last_value:,.0f}",
            "Growth across selected period": f"{growth:,.1f}%" if growth is not None else "N/A",
        })
    st.dataframe(pd.DataFrame(summary), use_container_width=True, hide_index=True)

with st.expander("About the data and methodology"):
    st.markdown(
        "- Source: [World Bank Open Data](https://data.worldbank.org/).\n"
        "- GDP is displayed in current US dollars, not inflation-adjusted dollars.\n"
        "- The repository dataset covers 1960–2022.\n"
        "- Missing values are excluded from charts and shown as unavailable in summaries.\n"
        "- This is an educational portfolio project, not an official economic forecast."
    )
