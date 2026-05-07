import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")

# User Input
city = input("Enter city name: ")

# API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)
    data = response.json()

    # Error Handling
    if data["cod"] != 200:
        print("City not found!")
        exit()

    # Extract Weather Information
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]

    print("\n===== WEATHER REPORT =====")
    print(f"City: {city}")
    print(f"Temperature: {temperature} °C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {weather}")

    alerts = []

    # Alert Conditions
    if temperature > 35:
        alerts.append("🔥 High Temperature Alert")

    if humidity > 80:
        alerts.append("💧 High Humidity Alert")

    if "rain" in weather.lower():
        alerts.append("🌧 Rain Alert")

    # Display Alerts
    print("\n===== ALERTS =====")

    if alerts:
        for alert in alerts:
            print(alert)
    else:
        print("No alerts")

    # Save Report
    report = {
        "City": city,
        "Temperature": temperature,
        "Humidity": humidity,
        "Condition": weather,
        "Date": datetime.now()
    }

    df = pd.DataFrame([report])

    df.to_csv("reports/weather_report.csv", index=False)

    print("\nReport saved successfully!")

    # Visualization
    labels = ["Temperature", "Humidity"]
    values = [temperature, humidity]

    plt.figure(figsize=(6, 4))
    plt.bar(labels, values)

    plt.title(f"Weather Analysis - {city}")

    plt.savefig("images/weather_chart.png")

    print("Chart saved successfully!")

    plt.show()

except Exception as e:
    print("Error:", e)