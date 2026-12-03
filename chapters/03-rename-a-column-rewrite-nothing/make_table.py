import pyarrow.parquet as pq

from lake import catalog

cat = catalog()
cat.create_namespace_if_not_exists("bike")
schema = pq.read_schema("data/raw/trips/2026-11-01.parquet")
trips = cat.create_table_if_not_exists("bike.trips", schema=schema)
print(trips.schema())
print(cat.list_tables("bike"))
