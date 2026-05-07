# 🌦️ Weather Forecast & Alert Dashboard

An interactive Weather Forecast & Alert Application built using Python, Streamlit, OpenWeatherMap API, Pandas, and Matplotlib.

This project fetches real-time weather data, analyzes weather conditions, generates intelligent alerts, visualizes weather insights, and creates downloadable reports.
---

# 🚀 Features

* 🌍 Real-time weather fetching using API
* 🌡 Temperature monitoring
* 💧 Humidity analysis
* 🌪 Wind speed tracking
* 📈 Pressure monitoring
* 🚨 Weather alert generation
* 📊 Interactive weather visualization
* 📋 Weather summary table
* 💾 CSV report generation
* 🌐 Streamlit dashboard interface

---

# 🛠 Tech Stack

* Python
* Streamlit
* OpenWeatherMap API
* Pandas
* Matplotlib
* Requests
* Python-dotenv

---

# 📂 Project Structure

```text
Weather-Forecast-Alert-Application/
│
├── images/
├── reports/
├── .env.example
├── .gitignore
├── dashboard.py
├── main.py
├── README.md
└── requirements.txt
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/skkiranmayee-789/Weather-Forecast-Alert-Application.git
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 API Setup

This project uses the OpenWeatherMap API.

Create a free API key from:

https://openweathermap.org/api

Create a `.env` file:

```text
API_KEY=YOUR_OPENWEATHERMAP_API_KEY
```

---

# ▶️ Run Terminal Version

```bash
python main.py
```

---

# ▶️ Run Dashboard Version

```bash
streamlit run dashboard.py
```

Dashboard will open in browser automatically.

Usually at:

```text
http://localhost:8501
```

---

# 📊 Dashboard Features

* Interactive weather dashboard
* Real-time weather metrics
* Alert thresholds
* Weather visualization chart
* CSV report generation
* User-friendly UI

---

# 🚨 Weather Alerts

The system generates alerts for:

* High Temperature
* High Humidity
* Rain Conditions

---

# 📸 Project Screenshots

## 🖥 Dashboard Home

![Dashboard Home](images/dashboard_home.png)

---
## ⌨️ User Input Interface

![Dashboard Input](images/dashboard_input_screen.png)

---
## 🌦 Weather Metrics Dashboard

![Weather Metrics](images/dashboard_metrics.png)

---

## 📊 Weather Visualization

![Weather Visualization](images/weather_visualization.png)

---

# 📈 Sample Output

```text
Temperature: 34°C
Humidity: 52%
Wind Speed: 5.14 m/s
Condition: Haze
```

---

# 💾 Generated Report

CSV weather reports are automatically saved inside:

```text
reports/weather_report.csv
```

---

# 🧠 Learning Outcomes

Through this project, I learned:

* API Integration
* JSON Data Parsing
* Dashboard Development
* Data Visualization
* Report Generation
* Python Automation
* Error Handling
* Streamlit UI Development

---

# 🔮 Future Improvements

* 5-day weather forecast
* Email alerts
* SMS notifications
* Multi-city comparison
* Historical weather tracking
* AI-based forecasting

---

# 📌 Industry Relevance

This project demonstrates practical skills used in:

* Python Development
* Data Analytics
* API Integration
* Dashboard Development
* Automation Engineering

---

# 👨‍💻 Author

Developed by Sivvam Karthikeya Kiranmayee as a portfolio project for learning Python, API Integration, Data Visualization, and Dashboard Development.
