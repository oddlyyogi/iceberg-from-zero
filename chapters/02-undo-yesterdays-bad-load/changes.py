import duckdb

from lake import catalog

table = catalog().load_table("bike.trips")
since = table.snapshot_by_name("nov-03-good").snapshot_id
scan = table.incremental_append_scan(from_snapshot_id_exclusive=since)
new = scan.to_arrow()
q = "SELECT started_at::DATE AS day, count(*) AS rows FROM new GROUP BY ALL"
duckdb.sql(q).show()
