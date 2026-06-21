from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=os.getenv(
        "KAFKA_BOOTSTRAP_SERVERS"
    )
)

import psycopg2

conn = psycopg2.connect(
    host=os.getenv("POSTGRES_HOST"),
    port=os.getenv("POSTGRES_PORT"),
    database=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .master(os.getenv("SPARK_MASTER_URL"))
    .appName("my-app")
    .getOrCreate()
)

requests.post(
    f"{AIRFLOW_URL}/api/v1/dags/my_dag/dagRuns",
    auth=(username, password)
)