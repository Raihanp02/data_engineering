from pyspark.sql import SparkSession
from pyspark.sql.functions import col


def main():

    spark = (
        SparkSession.builder
        .appName("UserTransform")
        .getOrCreate()
    )

    df = spark.read.parquet(
        "s3://data/raw/users"
    )

    result = (
        df
        .filter(col("age") >= 18)
    )

    result.write.mode("overwrite").parquet(
        "s3://data/processed/users"
    )


if __name__ == "__main__":
    main()