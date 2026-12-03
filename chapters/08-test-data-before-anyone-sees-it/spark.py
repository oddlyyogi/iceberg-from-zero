from pathlib import Path

from pyspark.sql import SparkSession

JAR = Path("jars/iceberg-spark-runtime-4.1_2.13-1.12.0.jar").resolve()


def session(app="iceberg-from-zero"):
    builder = (
        SparkSession.builder.master("local[2]")
        .appName(app)
        .config("spark.jars", str(JAR))
        .config("spark.sql.extensions",
                "org.apache.iceberg.spark.extensions."
                "IcebergSparkSessionExtensions")
        .config("spark.sql.catalog.lake",
                "org.apache.iceberg.spark.SparkCatalog")
        .config("spark.sql.catalog.lake.type", "rest")
        .config("spark.sql.catalog.lake.uri", "http://localhost:8181")
        .config("spark.sql.defaultCatalog", "lake")
        .config("spark.sql.session.timeZone", "UTC")
        .config("spark.ui.showConsoleProgress", "false")
        .config("spark.driver.memory", "2g")
    )
    spark = builder.getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    return spark
