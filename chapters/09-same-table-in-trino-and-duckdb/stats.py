from lake import catalog

trips = catalog().load_table("bike.trips")
for f in trips.inspect.files().to_pylist():
    m = f["readable_metrics"]["started_at"]
    low, high = m["lower_bound"], m["upper_bound"]
    print(low, "..", high, "nulls:", m["null_value_count"])

day2 = ("started_at >= '2026-11-02T00:00:00+00:00' and "
        "started_at < '2026-11-03T00:00:00+00:00'")
plan = trips.scan(row_filter=day2).plan_files()
print("files to read:", len(list(plan)), "of", len(trips.inspect.files()))
big = trips.scan(row_filter="fare >= 30").plan_files()
print("fare >= 30:", len(list(big)), "file(s)")
