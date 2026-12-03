import pyarrow as pa
import pyarrow.parquet as pq

from lake import catalog

table = catalog().load_table("bike.trips")
day = pq.read_table("data/raw/trips/2026-11-07.parquet")
day = day.rename_columns({"fare": "fare_usd"}).slice(0, 5)
extra = day.append_column("coupon", pa.array(["X"] * 5))
no_id = day.drop_columns(["trip_id"])
i = day.schema.get_field_index("fare_usd")
text = pa.array([str(v) for v in day["fare_usd"].to_pylist()])
as_text = day.set_column(i, "fare_usd", text)
tries = (("extra coupon", extra), ("missing trip_id", no_id),
         ("fare as text", as_text))
for name, batch in tries:
    try:
        table.append(batch)
    except ValueError as err:
        print(name, "->", str(err).splitlines()[0])
