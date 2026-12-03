import duckdb

from lake import catalog

table = catalog().load_table("bike.trips")
now = table.current_snapshot()
old = table.snapshot_by_id(now.parent_snapshot_id)
cols = ("started_at", "fare")
b = table.scan(snapshot_id=old.snapshot_id, selected_fields=cols).to_arrow()
a = table.scan(snapshot_id=now.snapshot_id, selected_fields=cols).to_arrow()
duckdb.sql("""
    WITH x AS (SELECT started_at::DATE d, sum(fare) f FROM b GROUP BY d),
         y AS (SELECT started_at::DATE d, sum(fare) f FROM a GROUP BY d)
    SELECT coalesce(x.d, y.d) AS day, x.f AS before, y.f AS now
    FROM x FULL JOIN y ON x.d = y.d ORDER BY day
""").show()
