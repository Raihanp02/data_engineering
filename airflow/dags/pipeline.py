from airflow import DAG
from airflow.operators.python import PythonOperator

def train_model():
    print("training")

with DAG(
    dag_id="retrain_yolo",
    schedule="@weekly"
) as dag:

    collect_data = PythonOperator(
        task_id="collect_data",
        python_callable=collect_images
    )

    train = PythonOperator(
        task_id="train_model",
        python_callable=train_yolo
    )

    deploy = PythonOperator(
        task_id="deploy_model",
        python_callable=deploy_api
    )


collect_data >> train >> deploy

# spark job example
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator

task = SparkSubmitOperator(
    task_id="spark_transform",
    application="/jobs/transform.py",
    conn_id="spark_default"
)

from airflow.providers.docker.operators.docker import DockerOperator

extract = DockerOperator(
    task_id="extract_data",
    image="company/extract:v1",
    command="python extract.py",
    docker_url="unix://var/run/docker.sock",
)