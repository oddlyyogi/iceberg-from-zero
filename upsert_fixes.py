import pyarrow.compute as pc
import pyarrow.parquet as pq
from pyiceberg.expressions import In

from lake import catalog

fixes = pq.read_table("data/raw/rider_fixes.parquet")
table = catalog().load_table("bike.trips")
ids = fixes["trip_id"].to_pylist()
current = table.scan(row_filter=In("trip_id", ids)).to_arrow()
new_fare = dict(zip(ids, fixes["fare"].to_pylist()))
fares = [new_fare[t] for t in current["trip_id"].to_pylist()]
i = current.schema.get_field_index("fare_usd")
kind = current.schema.field(i).type
fixed = current.set_column(i, "fare_usd", pc.cast(fares, kind))
result = table.upsert(fixed)
print("updated:", result.rows_updated, "inserted:", result.rows_inserted)
