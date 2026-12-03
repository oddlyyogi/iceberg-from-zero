import duckdb

from lake import catalog

table = catalog().load_table("bike.trips")
snaps = table.inspect.snapshots()
duckdb.sql("""
    SELECT committed_at, snapshot_id, operation,
           summary['source-file'] AS source,
           summary['added-records'] AS added
    FROM snaps ORDER BY committed_at
""").show()
