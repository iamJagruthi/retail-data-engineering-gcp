from airflow import DAG
from airflow.operators.empty import EmptyOperator
from datetime import datetime

with DAG(
    dag_id="first_dag",
    start_date=datetime(2026,10,7),
    schedule=None,
    catchup=False,
    tags=["training"],
) as dag:
    
    start = EmptyOperator(task_id="start")

    end = EmptyOperator(task_id="end")

    start >> end