from lake import catalog

trips = catalog().load_table("bike.trips")
print("trips:", trips.scan().count())

scan = trips.scan(
    row_filter="fare >= 15 and member == false",
    selected_fields=("trip_id", "started_at", "duration_s", "fare"),
)
con = scan.to_duckdb(table_name="big_fares")
con.sql("FROM big_fares ORDER BY fare DESC LIMIT 5").show()

from pyiceberg.expressions import And, EqualTo, GreaterThanOrEqual
typed = And(GreaterThanOrEqual("fare", 15), EqualTo("member", False))
print("casual fares of 15 or more:", trips.scan(row_filter=typed).count())
