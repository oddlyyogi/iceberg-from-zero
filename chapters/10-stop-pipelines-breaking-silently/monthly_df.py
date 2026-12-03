from pyspark.sql import functions as F

from spark import session

spark = session()
trips = spark.table("bike.trips_2025")
summer = trips.where("bike_type = 'electric'")
summer = summer.where("month(started_at) IN (6, 7, 8)")
paid = F.when(F.col("fare_usd") > 0, F.col("fare_usd"))
month = F.month("started_at").alias("month")
result = summer.groupBy(month).agg(
    F.count("*").alias("trips"),
    F.round(F.avg(paid), 2).alias("avg_paid_fare"))
result.orderBy("month").show()
