import duckdb

from lake import catalog

table = catalog().load_table("bike.trips")
a = table.snapshot_by_name("nov-04-good").snapshot_id
b = table.snapshot_by_name("nov-05-good").snapshot_id
scan = table.incremental_append_scan(
    from_snapshot_id_exclusive=a, to_snapshot_id_inclusive=b)
new = scan.to_arrow()
q = "SELECT started_at::DATE AS day, count(*) AS n FROM new GROUP BY ALL"
duckdb.sql(q).show()
