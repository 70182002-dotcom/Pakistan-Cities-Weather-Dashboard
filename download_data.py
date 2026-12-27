"""Download hourly historical weather for ten Pakistani cities from Open-Meteo.
Check/confirm the dataset choice with your instructor before final submission.
"""
import requests
import pandas as pd
from pathlib import Path
import time

CITIES = {
    "Lahore": (31.5204, 74.3587),
    "Karachi": (24.8607, 67.0011),
    "Islamabad": (33.6844, 73.0479),
    "Faisalabad": (31.4504, 73.1350),
    "Multan": (30.1575, 71.5249),
    "Peshawar": (34.0151, 71.5249),
    "Quetta": (30.1798, 66.9750),
    "Sialkot": (32.4945, 74.5229),
    "Rawalpindi": (33.5651, 73.0169),
    "Hyderabad": (25.3960, 68.3578),
}
VARIABLES = [
    "temperature_2m", "relative_humidity_2m", "dew_point_2m",
    "apparent_temperature", "precipitation", "rain", "cloud_cover",
    "wind_speed_10m", "wind_direction_10m", "pressure_msl", "weather_code"
]
URL = "https://archive-api.open-meteo.com/v1/archive"

def weather_label(code):
    if pd.isna(code): return "Unknown"
    code = int(code)
    if code == 0: return "Clear"
    if code in (1, 2, 3): return "Partly cloudy / cloudy"
    if code in (45, 48): return "Fog"
    if code in (51, 53, 55, 56, 57): return "Drizzle"
    if code in (61, 63, 65, 66, 67): return "Rain"
    if code in (71, 73, 75, 77): return "Snow"
    if code in (80, 81, 82): return "Rain showers"
    if code in (85, 86): return "Snow showers"
    if code in (95, 96, 99): return "Thunderstorm"
    return "Other"

def main():
    chunks = []
    for city, (lat, lon) in CITIES.items():
        params = {
            "latitude": lat, "longitude": lon,
            "start_date": "2024-01-01", "end_date": "2025-12-31",
            "hourly": ",".join(VARIABLES),
            "timezone": "Asia/Karachi"
        }
        print(f"Downloading {city}...")
        response = requests.get(URL, params=params, timeout=180)
        response.raise_for_status()
        payload = response.json()
        if "hourly" not in payload:
            raise RuntimeError(f"No hourly data returned for {city}: {payload}")
        part = pd.DataFrame(payload["hourly"])
        part.insert(0, "city", city)
        part.rename(columns={"time": "date"}, inplace=True)
        chunks.append(part)
        time.sleep(0.3)

    data = pd.concat(chunks, ignore_index=True)
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["weather_label"] = data["weather_code"].apply(weather_label)
    data = data.drop_duplicates()
    data = data.sort_values(["city", "date"])
    out = Path("data")
    out.mkdir(exist_ok=True)
    target = out / "pakistan_weather.csv"
    data.to_csv(target, index=False)
    print(f"\nSaved: {target}")
    print(f"Rows: {len(data):,} | Columns: {len(data.columns)}")
    print("Preview:")
    print(data.head())

if __name__ == "__main__":
    main()
