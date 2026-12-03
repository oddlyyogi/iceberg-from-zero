import pyarrow.parquet as pq

from lake import catalog

table = catalog().load_table("bike.trips")
incoming = pq.read_schema("data/raw/trips_v2/2026-12-01.parquet")

with table.update_schema() as update:
    update.union_by_name(incoming)
print(table.schema().find_field("rider_age"))
