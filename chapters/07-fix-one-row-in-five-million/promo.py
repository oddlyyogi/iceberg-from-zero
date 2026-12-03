import pyarrow as pa
import pyarrow.parquet as pq
from pyiceberg.types import StringType

from lake import catalog

day = pq.read_table("data/raw/trips/2026-11-07.parquet")
day = day.rename_columns({"fare": "fare_usd"})
codes = pa.array(["WINTER10"] * day.num_rows)
day = day.append_column("promo_code", codes)

table = catalog().load_table("bike.trips")
with table.transaction() as tx:
    with tx.update_schema() as update:
        update.add_column("promo_code", StringType())
    tx.append(day)
print(table.schema().find_field("promo_code"))
print(table.metadata_location.split("/")[-1])
