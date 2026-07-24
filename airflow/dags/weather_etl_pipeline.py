from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "alfajri",
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="weather_etl_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 7, 22),
    schedule="@hourly",
    catchup=False,
    tags=["weather", "etl"],
) as dag:

    run_etl = BashOperator(
        task_id="run_weather_etl",
        bash_command="python /opt/airflow/project/main.py",
    )