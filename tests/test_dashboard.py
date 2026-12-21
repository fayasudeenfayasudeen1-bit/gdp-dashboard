"""Unit tests for GDP data preparation and growth calculations."""
import unittest

import pandas as pd

from streamlit_app import calculate_growth, prepare_gdp_data


class GDPDashboardTests(unittest.TestCase):
    def test_prepare_gdp_data_converts_wide_data_to_long_format(self):
        raw = pd.DataFrame({
            "Country Name": ["Exampleland", "Sample Republic"],
            "Country Code": ["EXM", "SMP"],
            "1960": [100, 200],
            "1961": [110, None],
        })
        result = prepare_gdp_data(raw)
        self.assertEqual(len(result), 4)
        example = result[result["Country Code"] == "EXM"].sort_values("Year")
        self.assertEqual(example["Year"].tolist(), [1960, 1961])
        self.assertEqual(example["GDP"].tolist(), [100, 110])
        self.assertEqual(result.loc[result["Country Code"] == "SMP", "GDP"].isna().sum(), 1)

    def test_prepare_gdp_data_requires_country_code(self):
        with self.assertRaisesRegex(ValueError, "Country Code"):
            prepare_gdp_data(pd.DataFrame({"1960": [100]}))

    def test_prepare_gdp_data_requires_year_columns(self):
        with self.assertRaisesRegex(ValueError, "No GDP year columns"):
            prepare_gdp_data(pd.DataFrame({"Country Code": ["EXM"], "Name": ["Example"]}))

    def test_growth_percentage(self):
        self.assertAlmostEqual(calculate_growth(100, 125), 25.0)

    def test_growth_handles_missing_or_zero_baseline(self):
        self.assertIsNone(calculate_growth(0, 125))
        self.assertIsNone(calculate_growth(None, 125))
        self.assertIsNone(calculate_growth(100, None))


if __name__ == "__main__":
    unittest.main()
