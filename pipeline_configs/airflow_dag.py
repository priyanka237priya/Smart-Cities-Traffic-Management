from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "smart_city_data_team",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="smart_city_traffic_grievance_pipeline",
    default_args=default_args,
    description="End-to-end Smart City Traffic and Citizen Grievance ETL & ML Pipeline",
    start_date=datetime(2026, 1, 1),
    schedule_interval="@daily",
    catchup=False,
) as dag:

    preprocess_data = BashOperator(
        task_id="preprocess_with_polars_and_pyspark",
        bash_command="python src/polars_analysis.py && python src/pyspark_data_processing.py",
    )

    load_to_postgres = BashOperator(
        task_id="load_cleaned_data_to_postgres",
        bash_command="python import_to_postgres.py",
    )

    run_dbt_models = BashOperator(
        task_id="run_dbt_transformations_and_tests",
        bash_command="cd dbt_project && dbt run && dbt test",
    )

    train_grievance_ml = BashOperator(
        task_id="train_and_score_grievance_classifier",
        bash_command="python ml_model/train_grievance_model.py",
    )

    preprocess_data >> load_to_postgres >> run_dbt_models >> train_grievance_ml
