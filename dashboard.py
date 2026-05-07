import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv
import os
from datetime import datetime

# Load API Key
load_dotenv()
API_KEY = os.getenv("API_KEY")

# Page Configuration
st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌦️",
    layout="wide"
)

# Title
st.title("🌦️ Weather Forecast & Alert Dashboard")
st.write("Real-Time Weather Monitoring using Python")

# Sidebar
st.sidebar.header("Weather Settings")

city = st.sidebar.text_input("Enter City Name")

# Alert Thresholds
temp_threshold = st.sidebar.slider(
    "High Temperature Alert (°C)",
    30,
    50,
    35
)

humidity_threshold = st.sidebar.slider(
    "High Humidity Alert (%)",
    50,
    100,
    80
)

# Button
if st.sidebar.button("Fetch Weather"):

    # API URL
    url = (
        f"https://api.openweathermap.org/data/2.5/weather?q={city}"
        f"&appid={API_KEY}&units=metric"
    )

    try:
        response = requests.get(url)
        data = response.json()

        # Error Handling
        if data["cod"] != 200:
            st.error(f"Error: {data['message']}")

        else:
            # Weather Data
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            pressure = data["main"]["pressure"]
            weather = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]

            # Metrics
            col1, col2, col3, col4 = st.columns(4)

            col1.metric("🌡 Temperature", f"{temperature} °C")
            col2.metric("💧 Humidity", f"{humidity}%")
            col3.metric("🌪 Wind Speed", f"{wind_speed} m/s")
            col4.metric("📈 Pressure", f"{pressure} hPa")

            # Weather Condition
            st.subheader("☁ Current Weather")
            st.info(weather.title())

            # Alerts
            st.subheader("🚨 Weather Alerts")

            alerts = []

            if temperature > temp_threshold:
                alerts.append("🔥 High Temperature Alert")

            if humidity > humidity_threshold:
                alerts.append("💧 High Humidity Alert")

            if "rain" in weather.lower():
                alerts.append("🌧 Rain Alert")

            if alerts:
                for alert in alerts:
                    st.warning(alert)
            else:
                st.success("No Alerts")

            # Data Table
            st.subheader("📋 Weather Summary")

            report = {
                "City": city,
                "Temperature": temperature,
                "Humidity": humidity,
                "Pressure": pressure,
                "Wind Speed": wind_speed,
                "Condition": weather,
                "Date": datetime.now()
            }

            df = pd.DataFrame([report])

            st.dataframe(df)

            # Save CSV
            os.makedirs("reports", exist_ok=True)

            csv_path = "reports/weather_report.csv"

            df.to_csv(csv_path, index=False)

            st.success("CSV Report Saved")

            # Visualization
            st.subheader("📊 Weather Visualization")

            labels = [
                 "Temperature",
                 "Humidity",
                 "Wind Speed"
            ]

            values = [
                temperature,
                humidity,
                wind_speed
            ]

            fig, ax = plt.subplots(figsize=(8, 4))

            ax.bar(labels, values)

            ax.set_title(f"Weather Analysis - {city}")

            st.pyplot(fig)

            # Save Chart
            os.makedirs("images", exist_ok=True)

            fig.savefig("images/weather_chart.png")

            st.success("Weather Chart Saved")

    except Exception as e:
        st.error(f"Error: {e}")