"""
Example DAG demonstrating clean architecture.

This DAG contains only orchestration logic, while all business logic
is implemented in the src/ package following clean architecture principles.
"""
import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator
from pathlib import Path
import sys

# Add src directory to Python path to import business logic
SRC_DIR = Path(__file__).resolve().parents[2] / "src"
sys.path.append(str(SRC_DIR))

from application.use_cases import run_sample_job, run_batch_job

# DAG definition
with DAG(
    dag_id="example_clean_dag",
    start_date=pendulum.datetime(2025, 1, 1, tz="UTC"),
    schedule=None,  # Manual trigger only
    catchup=False,
    default_args={
        "owner": "airflow",
        "retries": 1,
        "retry_delay": pendulum.duration(minutes=5),
    },
    tags=["clean", "rabbitmq", "celery", "example"],
    description="Example DAG demonstrating clean architecture with business logic in src/",
) as dag:

    # Single task using PythonOperator
    single_task = PythonOperator(
        task_id="single_task",
        python_callable=run_sample_job,
        op_kwargs={
            "payload": {
                "name": "marmar",
                "value": 42,
                "metadata": {
                    "source": "airflow_dag",
                    "priority": "high",
                    "tags": ["example", "clean_architecture"]
                }
            }
        },
        doc="Execute sample job using clean architecture business logic",
    )

    # Batch processing task (optional)
    batch_task = PythonOperator(
        task_id="batch_task",
        python_callable=run_batch_job,
        op_kwargs={
            "payloads": [
                {"name": "entity_1", "value": 10, "metadata": {"batch": 1}},
                {"name": "entity_2", "value": 75, "metadata": {"batch": 1}},
                {"name": "entity_3", "value": 30, "metadata": {"batch": 1}},
            ]
        },
        doc="Execute batch job processing multiple entities",
    )

    # Task dependencies (optional - can run independently)
    # single_task >> batch_task

    # For now, just the single task
    single_task
