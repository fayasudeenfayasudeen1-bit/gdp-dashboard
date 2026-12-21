# Global GDP Explorer

An interactive Streamlit dashboard for exploring gross domestic product (GDP) across countries and years using a bundled World Bank dataset.

## Project overview

This project demonstrates a practical data-analysis workflow: loading a wide-format CSV, reshaping it with Pandas, handling missing observations, filtering countries and years, and presenting economic trends in an interactive dashboard.

## Features

- Explore GDP trends across countries and economies.
- Select a custom year range.
- Compare multiple countries on one chart.
- View the latest available GDP value within the selected period.
- Calculate growth across the selected period when comparable values exist.
- Handle missing country-year observations without crashing.
- Cache processed data to make Streamlit reruns faster.

## Technology

- Python
- Pandas
- Streamlit
- GitHub Actions

## Dataset

The repository includes `data/gdp_data.csv`, based on World Bank Open Data. The dashboard currently uses annual observations from **1960 to 2022**. GDP values are in current US dollars and are not adjusted for inflation.

Source: [World Bank Open Data](https://data.worldbank.org/).

Missing values are not estimated. They are excluded from charts and shown as unavailable in the country summary.

## Project structure

```text
gdp-dashboard/
├── .github/
│   └── workflows/
│       └── tests.yml
├── data/
│   └── gdp_data.csv
├── tests/
│   └── test_dashboard.py
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── streamlit_app.py
```

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The app opens locally at http://localhost:8501.

## Run tests

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs syntax checks and unit tests on pushes and pull requests targeting `main`.

## Deploy

The app can be deployed using [Streamlit Community Cloud](https://share.streamlit.io/):

1. Sign in with GitHub.
2. Create a new app and select this repository.
3. Select the `main` branch.
4. Set the entry-point file to `streamlit_app.py`.
5. Deploy and test the public app.

A public deployment URL should only be added here after the app has actually been deployed and verified.

## Limitations

- The included dataset ends in 2022; it is not a live data connection.
- GDP in current US dollars can be affected by inflation and exchange-rate movements.
- Missing observations are not imputed.
- This dashboard is for educational and portfolio demonstration purposes.

## License

See [LICENSE](LICENSE).
