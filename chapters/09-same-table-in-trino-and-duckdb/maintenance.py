from datetime import datetime, timedelta, timezone

from spark import session

TABLES = ["bike.trips", "bike.trips_2025",
          "bike.stations", "bike.daily_revenue"]
spark = session("maintenance")

for t in TABLES:
    spark.sql(f"CALL lake.system.rewrite_data_files(table => '{t}', "
              "options => map('remove-dangling-deletes', 'true'))")
    spark.sql(f"CALL lake.system.rewrite_manifests('{t}')")
    cutoff = datetime.now(timezone.utc) - timedelta(days=7)
    week = cutoff.strftime("TIMESTAMP '%Y-%m-%d %H:%M:%S'")
    spark.sql(f"CALL lake.system.expire_snapshots(table => '{t}', "
              f"older_than => {week}, retain_last => 10)")
    spark.sql(f"CALL lake.system.remove_orphan_files(table => '{t}')")
    files = spark.sql(f"SELECT count(*) FROM {t}.files").collect()[0][0]
    print(t, "files:", files)
