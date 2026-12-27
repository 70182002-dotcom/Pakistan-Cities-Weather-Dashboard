import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

sns.set_theme(style="whitegrid")

def render_all_charts(df):
    st.header("Weather Visualizations")

    # 1. Pie chart
    st.subheader("1. Pie Chart — Records by City")
    fig, ax = plt.subplots()
    df["city"].value_counts().plot.pie(autopct="%1.1f%%", ax=ax, ylabel="")
    ax.set_title("Proportion of Weather Records by City")
    st.pyplot(fig)
    plt.close(fig)

    # 2. Histogram
    st.subheader("2. Histogram — Temperature Distribution")
    fig, ax = plt.subplots()
    sns.histplot(df["temperature_2m"].dropna(), bins=30, kde=True, ax=ax)
    ax.set(title="Temperature Distribution", xlabel="Temperature (°C)", ylabel="Frequency")
    st.pyplot(fig)
    plt.close(fig)

    # 3. Line chart
    st.subheader("3. Line Chart — Average Temperature Over Time")
    trend = df.set_index("date").resample("D")["temperature_2m"].mean().dropna()
    fig, ax = plt.subplots()
    ax.plot(trend.index, trend.values, label="Average temperature")
    ax.set(title="Daily Average Temperature", xlabel="Date", ylabel="Temperature (°C)")
    ax.legend()
    fig.autofmt_xdate()
    st.pyplot(fig)
    plt.close(fig)

    # 4. Bar chart
    st.subheader("4. Bar Chart — Average Temperature by City")
    city_avg = df.groupby("city")["temperature_2m"].mean().sort_values()
    fig, ax = plt.subplots()
    city_avg.plot.bar(ax=ax)
    ax.set(title="Average Temperature by City", xlabel="City", ylabel="Temperature (°C)")
    ax.tick_params(axis="x", rotation=40)
    st.pyplot(fig)
    plt.close(fig)

    # 5. Scatter plot
    st.subheader("5. Scatter Plot — Temperature vs Humidity")
    fig, ax = plt.subplots()
    sns.scatterplot(data=df.sample(min(len(df), 5000), random_state=42),
                    x="temperature_2m", y="relative_humidity_2m", hue="city",
                    alpha=0.55, ax=ax, legend=False)
    ax.set(title="Temperature vs Relative Humidity", xlabel="Temperature (°C)", ylabel="Humidity (%)")
    st.pyplot(fig)
    plt.close(fig)

    # 6. Box plot
    st.subheader("6. Box Plot — Temperature Spread by City")
    fig, ax = plt.subplots()
    sns.boxplot(data=df, x="city", y="temperature_2m", ax=ax)
    ax.set(title="Temperature Spread by City", xlabel="City", ylabel="Temperature (°C)")
    ax.tick_params(axis="x", rotation=40)
    st.pyplot(fig)
    plt.close(fig)

    # 7. Heatmap
    st.subheader("7. Heatmap — Weather Feature Correlations")
    numeric = df.select_dtypes(include="number")
    corr = numeric.corr()
    fig, ax = plt.subplots(figsize=(10, 7))
    sns.heatmap(corr, cmap="coolwarm", center=0, annot=False, ax=ax)
    ax.set_title("Correlation Matrix of Numerical Weather Features")
    st.pyplot(fig)
    plt.close(fig)

    # 8. Area chart
    st.subheader("8. Area Chart — Daily Rainfall Over Time")
    rain = df.set_index("date").resample("D")["precipitation"].sum().dropna()
    fig, ax = plt.subplots()
    ax.fill_between(rain.index, rain.values, alpha=0.4, label="Rainfall")
    ax.plot(rain.index, rain.values)
    ax.set(title="Daily Rainfall", xlabel="Date", ylabel="Rainfall (mm)")
    ax.legend()
    fig.autofmt_xdate()
    st.pyplot(fig)
    plt.close(fig)

    # 9. Count plot
    st.subheader("9. Count Plot — Weather Conditions")
    fig, ax = plt.subplots(figsize=(10, 4))
    order = df["weather_label"].value_counts().index
    sns.countplot(data=df, x="weather_label", order=order, ax=ax)
    ax.set(title="Frequency of Weather Conditions", xlabel="Weather Condition", ylabel="Count")
    ax.tick_params(axis="x", rotation=35)
    st.pyplot(fig)
    plt.close(fig)

    # 10. Violin plot
    st.subheader("10. Violin Plot — Temperature Distribution by City")
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.violinplot(data=df, x="city", y="temperature_2m", inner="quartile", ax=ax)
    ax.set(title="Temperature Distribution by City", xlabel="City", ylabel="Temperature (°C)")
    ax.tick_params(axis="x", rotation=40)
    st.pyplot(fig)
    plt.close(fig)
