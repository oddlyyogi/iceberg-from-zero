import duckdb
from pyiceberg.transforms import MonthTransform

from lake import catalog

cat = catalog()
cols = ("started_at", "fare_usd")
trips = cat.load_table("bike.trips").scan(selected_fields=cols).to_arrow()
daily = duckdb.sql("""
    SELECT started_at::DATE AS day, count(*) AS trips,
           sum(fare_usd) AS revenue
    FROM trips GROUP BY day ORDER BY day
""").to_arrow_table()
table = cat.create_table("bike.daily_revenue", schema=daily.schema)
with table.update_spec() as update:
    update.add_field("day", MonthTransform(), "month")
table.append(daily)
for p in table.inspect.partitions().to_pylist():
    print(p["partition"]["month"], p["record_count"])
