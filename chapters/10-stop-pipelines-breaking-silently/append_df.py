from pyspark.sql import functions as F

from spark import session

spark = session()
late = spark.table("bike.trips_2025").where("trip_id >= 30000000")
more = late.withColumn("trip_id", F.col("trip_id") + 1000)
more = more.withColumn("bike_id", F.lit(1002))
more.writeTo("bike.trips_2025").append()
print(spark.table("bike.trips_2025").count())
