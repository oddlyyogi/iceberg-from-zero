import sys

import duckdb

from lake import catalog

table = catalog().load_table("bike.trips")
sid = int(sys.argv[1]) if len(sys.argv) > 1 else None
cols = ("trip_id", "duration_s", "fare_usd")
data = table.scan(snapshot_id=sid, selected_fields=cols).to_arrow()
rules = {
    "negative or zero duration": "duration_s <= 0",
    "fare of 100 or more": "fare_usd >= 100",
}
bad = 0
for name, cond in rules.items():
    q = f"SELECT count(*) FROM data WHERE {cond}"
    n = duckdb.sql(q).fetchall()[0][0]
    print(f"{name}: {n}")
    bad += n
sys.exit(1 if bad else 0)
