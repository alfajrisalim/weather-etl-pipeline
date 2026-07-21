# 🌤 Weather ETL Pipeline

A simple ETL (Extract, Transform, Load) pipeline built with Python that extracts real-time weather data from the Open-Meteo API and stores it into a PostgreSQL database.

---

## 📌 Project Overview

This project demonstrates the basic workflow of a Data Engineering pipeline:

1. Extract weather data from the Open-Meteo API.
2. Transform the JSON response into a structured Python dictionary.
3. Load the processed data into a PostgreSQL database.
4. Record execution logs for monitoring and debugging.

This project was created to practice fundamental Data Engineering concepts such as ETL, API integration, modular programming, logging, configuration management, and PostgreSQL.

---

## 🛠 Tech Stack

- Python 3
- PostgreSQL
- Requests
- psycopg2-binary
- Logging
- Git & GitHub

---

## 📂 Project Structure

```text
weather-etl/
│
├── config/
│   ├── __init__.py
│   └── config.py
│
├── extract/
│   ├── __init__.py
│   └── weather_api.py
│
├── load/
│   ├── __init__.py
│   └── postgres.py
│
├── logs/
│   └── etl.log
│
├── .env
├── .env.example
├── .gitignore
├── logger.py
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Features

- Extract weather data from Open-Meteo API
- Store weather data into PostgreSQL
- Modular project structure
- Error handling using try-except
- Logging for monitoring
- Environment configuration

---

## 🚀 How to Run

Clone the repository

```bash
git clone <repository-url>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Configure your `.env` file.

Run the project

```bash
python main.py
```

---

## 📊 Sample Log

```text
2026-07-21 INFO Mengambil data dari Jakarta
2026-07-21 INFO Jakarta berhasil disimpan
```

---

## 🎯 Future Improvements

- Docker
- Apache Airflow
- Unit Testing
- CI/CD
- Cloud Deployment (AWS)

---

## 👤 Author

**Alfajri Salim**

Master's Student in Informatics

Aspiring Data Engineer