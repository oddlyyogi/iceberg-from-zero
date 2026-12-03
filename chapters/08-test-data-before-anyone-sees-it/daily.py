from lake import catalog

table = catalog().load_table("bike.trips")
scan = table.scan(selected_fields=("started_at", "duration_s", "fare_usd"))
con = scan.to_duckdb(table_name="trips")
con.sql("""
    SELECT started_at::DATE AS day, count(*) AS rides,
           sum(fare_usd) AS revenue, min(duration_s) AS shortest_s
    FROM trips GROUP BY day ORDER BY day
""").show()
