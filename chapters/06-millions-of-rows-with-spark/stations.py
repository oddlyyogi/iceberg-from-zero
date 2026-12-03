import pyarrow.parquet as pq

from lake import catalog

cat = catalog()
rows = pq.read_table("data/raw/stations.parquet")
stations = cat.create_table("bike.stations", schema=rows.schema)
with stations.update_spec() as update:
    update.add_identity("district")
stations.append(rows)
parts = stations.inspect.partitions()
for p in parts.to_pylist():
    print(p["partition"]["district"], p["record_count"], p["file_count"])
