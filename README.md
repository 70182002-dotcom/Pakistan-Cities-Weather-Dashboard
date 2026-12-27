# Pakistan Cities Weather Dashboard

An Exploratory Data Analysis (EDA) dashboard for hourly historical weather across ten cities in Pakistan.

## Dataset and approval
The included downloader retrieves hourly historical weather from the Open-Meteo Historical Weather API for 1 January 2024 through 31 December 2025. Cities: Lahore, Karachi, Islamabad, Faisalabad, Multan, Peshawar, Quetta, Sialkot, Rawalpindi and Hyderabad.

**Important:** The assignment says to confirm the dataset with the instructor before building. Get approval for this source, date range and city selection before final submission.

Source: https://open-meteo.com/en/docs/historical-weather-api  
Review the provider's current terms and attribution requirements before submission. Mention Open-Meteo as the source in your report.

## Setup (Windows / VS Code)
1. Install Python 3 and VS Code. In VS Code install the Python and Jupyter extensions.
2. Open this extracted project folder in VS Code.
3. Open Terminal > New Terminal.
4. Create and activate a virtual environment:

```bash
py -m venv .venv
.venv\Scripts\activate
```

5. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

6. Download the dataset:

```bash
python download_data.py
```

This creates `data/pakistan_weather.csv`.

7. Run the dashboard:

```bash
streamlit run app.py
```

## Project structure

```text
Pakistan_Cities_Weather_Dashboard/
├── data/
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── charts.py
├── filters.py
├── download_data.py
├── requirements.txt
└── README.md
```

## Required charts
Pie, histogram, line, bar, scatter, box, heatmap, area, count and violin plots are implemented in `charts.py`.

## Required filters
Date range, city category, temperature range, weather multi-select, city text search and reset are implemented in `app.py` and `filters.py`. All charts use the same filtered dataframe.

## Notes
- The downloader needs an internet connection and the API must be available.
- If the API changes or limits requests, check the Open-Meteo documentation.
- Do not invent findings: run the dashboard and record actual insights from your downloaded data.
- Add your own name, student ID, screenshots and findings before submission.
