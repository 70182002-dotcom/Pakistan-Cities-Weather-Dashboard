import pandas as pd

def apply_filters(df, date_range, selected_city, temp_range, selected_weather, search_text):
    result = df.copy()

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        start = pd.Timestamp(date_range[0])
        end = pd.Timestamp(date_range[1]) + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)
        result = result[(result["date"] >= start) & (result["date"] <= end)]

    if selected_city and selected_city != "All":
        result = result[result["city"] == selected_city]

    if temp_range and len(temp_range) == 2:
        result = result[result["temperature_2m"].between(temp_range[0], temp_range[1])]

    if selected_weather is not None:
        result = result[result["weather_label"].isin(selected_weather)]

    if search_text and search_text.strip():
        result = result[result["city"].str.contains(search_text.strip(), case=False, na=False)]

    return result
