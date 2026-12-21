"""Reusable data preparation and calculation helpers for the GDP dashboard."""
import pandas as pd

START_YEAR = 1960
END_YEAR = 2022


def prepare_gdp_data(raw: pd.DataFrame) -> pd.DataFrame:
    """Convert the World Bank wide-format file into country/year/GDP rows."""
    if "Country Code" not in raw.columns:
        raise ValueError("Dataset is missing required columns: ['Country Code']")

    year_columns = [
        str(year) for year in range(START_YEAR, END_YEAR + 1)
        if str(year) in raw.columns
    ]
    if not year_columns:
        raise ValueError("No GDP year columns (1960–2022) were found.")

    id_columns = ["Country Code"]
    if "Country Name" in raw.columns:
        id_columns.insert(0, "Country Name")

    result = raw.melt(
        id_vars=id_columns,
        value_vars=year_columns,
        var_name="Year",
        value_name="GDP",
    )
    result["Year"] = pd.to_numeric(result["Year"], errors="coerce").astype("Int64")
    result["GDP"] = pd.to_numeric(result["GDP"], errors="coerce")
    result["Country Code"] = result["Country Code"].astype(str).str.strip()
    result = result.dropna(subset=["Year", "Country Code"])
    result = result[result["Country Code"] != ""]
    return result.sort_values(["Country Code", "Year"]).reset_index(drop=True)


def calculate_growth(first_value, last_value):
    """Return percentage growth, or None when a meaningful comparison is unavailable."""
    if pd.isna(first_value) or pd.isna(last_value) or first_value <= 0:
        return None
    return (last_value / first_value - 1) * 100
