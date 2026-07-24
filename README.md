# 🌤 Weather ETL Pipeline

## 📌 Overview

This project is an end-to-end ETL pipeline built using Python, PostgreSQL, Docker, and Apache Airflow.

The pipeline automatically extracts weather data from the Open-Meteo API, validates the data, prevents duplicate records, and loads it into PostgreSQL. Apache Airflow schedules the pipeline to run automatically every hour.

---

## 🚀 Features

- Extract weather data from Open-Meteo API
- Data validation
- Logging
- PostgreSQL integration
- Dockerized application
- Apache Airflow scheduling
- Retry mechanism
- Duplicate prevention using PostgreSQL UNIQUE Constraint
- Automatic hourly execution

---

## 🛠 Tech Stack

- Python
- PostgreSQL
- Docker
- Apache Airflow
- Open-Meteo API

---

## 📂 Project Structure

```text
Initial Weather ETL Project
│
├── airflow/
│   └── dags/
│       └── weather_etl_pipeline.py
│
├── extract/
├── load/
├── logs/
├── sql/
├── utils/
│
├── config.py
├── main.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## 🔄 ETL Workflow

```
Open-Meteo API
        │
        ▼
Extract Data
        │
        ▼
Validate Data
        │
        ▼
Duplicate Check
        │
        ▼
Load to PostgreSQL
        ▲
        │
Apache Airflow Scheduler
```

---

## ▶ How to Run

Start PostgreSQL

```bash
docker compose up -d
```

Start Airflow

```bash
docker compose -f docker-compose-airflow.yml up -d
```

Open Airflow

```
http://localhost:8080
```

---

## 📊 Database

Database

```
weather_db
```

Table

```
weather
```

---

## 📈 Future Improvements

- Weather Forecast Pipeline
- Multiple Weather APIs
- Data Warehouse Integration
- dbt Transformation
- Dashboard Visualization