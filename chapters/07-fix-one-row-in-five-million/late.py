import datetime as dt
import sys

import pyarrow as pa
import pyarrow.parquet as pq

day = sys.argv[1]
trips = pq.read_table(f"data/raw/trips/{day}.parquet")
ids = trips["trip_id"].to_pylist()


def shift(trip_id):
    if trip_id % 10:
        return dt.timedelta(0)
    return dt.timedelta(days=trip_id // 10 % 6 + 1)


for col in ("started_at", "ended_at"):
    times = trips[col].to_pylist()
    moved = [t - shift(i) for t, i in zip(times, ids)]
    kind = trips.schema.field(col).type
    pos = trips.schema.get_field_index(col)
    trips = trips.set_column(pos, col, pa.array(moved, kind))

out = f"data/raw/trips/{day}-late.parquet"
pq.write_table(trips, out)
earliest = min(trips["started_at"].to_pylist())
print("wrote", trips.num_rows, "trips, earliest", earliest)
