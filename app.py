import streamlit as st
import pandas as pd
from pathlib import Path
from filters import apply_filters
from charts import render_all_charts

st.set_page_config(page_title="Pakistan Cities Weather Dashboard", page_icon="🌦️", layout="wide")

DATA_PATH = Path("data/pakistan_weather.csv")

st.title("🌦️ Pakistan Cities Weather Dashboard")
st.caption("Explore historical weather patterns across major cities of Pakistan.")

@st.cache_data
def load_data(path):
    df = pd.read_csv(path, parse_dates=["date"])
    return df

if not DATA_PATH.exists():
    st.warning("Weather dataset not found. Download it first using the button below.")
    if st.button("Download weather dataset"):
        with st.spinner("Downloading historical weather for 10 cities..."):
            import subprocess, sys
            result = subprocess.run([sys.executable, "download_data.py"], capture_output=True, text=True)
            if result.returncode == 0:
                st.success("Dataset downloaded. Refreshing dashboard...")
                st.cache_data.clear()
                st.rerun()
            else:
                st.error("Download failed. Check the error below.")
                st.code(result.stderr or result.stdout)
    st.stop()

df = load_data(DATA_PATH)
if df.empty:
    st.error("The dataset is empty. Run download_data.py again.")
    st.stop()

with st.sidebar:
    st.header("Dashboard Filters")
    if st.button("Reset / Clear Filters", use_container_width=True):
        st.session_state.clear()
        st.rerun()

    min_date = df["date"].min().date()
    max_date = df["date"].max().date()
    date_range = st.date_input("Date / Time Range", value=(min_date, max_date),
                               min_value=min_date, max_value=max_date, key="date_filter")

    cities = sorted(df["city"].dropna().unique().tolist())
    selected_city = st.selectbox("Category: City", ["All"] + cities, key="city_filter")

    tmin = float(df["temperature_2m"].min())
    tmax = float(df["temperature_2m"].max())
    temp_range = st.slider("Numerical Range: Temperature (°C)", tmin, tmax,
                           (tmin, tmax), key="temp_filter")

    weather_options = sorted(df["weather_label"].dropna().unique().tolist())
    selected_weather = st.multiselect("Multi-Select: Weather Type", weather_options,
                                      default=weather_options, key="weather_filter")

    search_text = st.text_input("Search / Text Filter: City", key="search_filter")

filtered = apply_filters(df, date_range, selected_city, temp_range, selected_weather, search_text)

st.caption(f"Showing {len(filtered):,} of {len(df):,} hourly records")
if filtered.empty:
    st.warning("No records match these filters. Change a filter or use Reset / Clear Filters.")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Records", f"{len(filtered):,}")
c2.metric("Average Temperature", f"{filtered['temperature_2m'].mean():.1f} °C")
c3.metric("Average Humidity", f"{filtered['relative_humidity_2m'].mean():.1f}%")
c4.metric("Total Rainfall", f"{filtered['precipitation'].sum():.1f} mm")

c5, c6, c7, c8 = st.columns(4)
c5.metric("Highest Temperature", f"{filtered['temperature_2m'].max():.1f} °C")
c6.metric("Lowest Temperature", f"{filtered['temperature_2m'].min():.1f} °C")
c7.metric("Average Wind Speed", f"{filtered['wind_speed_10m'].mean():.1f} km/h")
c8.metric("Average Cloud Cover", f"{filtered['cloud_cover'].mean():.1f}%")

render_all_charts(filtered)
st.divider()
st.subheader("Filtered Data Preview")
st.dataframe(filtered.head(500), use_container_width=True)
st.download_button("Download filtered CSV", filtered.to_csv(index=False).encode("utf-8"),
                   "filtered_pakistan_weather.csv", "text/csv")
