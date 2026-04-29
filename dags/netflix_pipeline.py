from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="netflix_data_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
) as dag:

    extract = BashOperator(
        task_id="extract_data",
        bash_command="python /opt/airflow/src/extract/extract.py"
    )

    transform_silver = BashOperator(
        task_id="transform_silver",
        bash_command="python /opt/airflow/src/transform/silver_transform.py"
    )

    transform_gold = BashOperator(
        task_id="transform_gold",
        bash_command="python /opt/airflow/src/transform/gold_transform.py"
    )

    extract >> transform_silver >> transform_gold
