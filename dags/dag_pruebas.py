from datetime import datetime, timedelta

from airflow.sdk import dag, task

from src.storage.storage import upload_file


@dag(
    dag_id="api_pipeline_aws",
    default_args={
        "owner": "data_engineering_lab",
        "depends_on_past": False,
        "email_on_failure": False,
        "retries": 1,
        "retry_delay": timedelta(minutes=3),
    },
    description="Pipeline Medallion (Bronze -> Silver -Gold)",
    schedule="@daily",
    start_date=datetime(2026, 7, 1),
    catchup=False,
    tags=["laboratorio"],
)

def test_s3():
  @task(task_id="crear_archivo_txt")
  def run_crear_archivo(logical_date=None) -> str:
    
    upload_file("data-lake", "test/hola.txt", "Hola MinIO")

    return "Exito"

  run_crear_archivo()

test_s3()