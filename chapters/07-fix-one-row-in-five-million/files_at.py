import duckdb

from lake import catalog

table = catalog().load_table("bike.trips")
tag = table.snapshot_by_name("nov-03-good").snapshot_id
old = table.inspect.files(snapshot_id=tag)
cur = table.inspect.files()
duckdb.sql("""
    SELECT parse_filename(coalesce(o.file_path, c.file_path)) AS file,
           o.file_path IS NOT NULL AS was, c.file_path IS NOT NULL AS is_now
    FROM old o FULL JOIN cur c ON o.file_path = c.file_path
    ORDER BY was DESC
""").show()
