from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from tasks.task1_extract import extract_func
from tasks.task2_load import load_staging_func
from tasks.task3_clean import clean_func
from tasks.task4_insert import insert_func


default_args = {
    "owner": "Lam_Phuc",
    "start_date": datetime(2025, 9, 10),
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="sales_debt_pipeline",
    default_args=default_args,
    schedule_interval="@daily",  
    catchup=False,
) as dag:

    task_1 = PythonOperator(
        task_id="extract",
        python_callable=extract_func,
    )
 
    task_2 = PythonOperator(
        task_id="load_staging",
        python_callable=load_staging_func , 
    )

    task_3 = PythonOperator(
        task_id="clean",
        python_callable=clean_func ,
        
    )

    task_4 = PythonOperator(
        task_id="insert",
        python_callable=insert_func ,
    )

    task_1 >> task_2 >> task_3 >> task_4