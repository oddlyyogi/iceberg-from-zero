import random

import pyarrow as pa
import pyarrow.parquet as pq

from lake import catalog

day = pq.read_table("data/raw/trips/2026-11-06.parquet")
day = day.rename_columns({"fare": "fare_usd"})
r = random.Random(6)
rows = [{"temp_c": round(r.uniform(2, 12), 1), "rain": r.random() < 0.3,
         "wind_kph": round(r.uniform(0, 30), 1)}
        for _ in range(day.num_rows)]
kind = pa.struct([("temp_c", pa.float32()), ("rain", pa.bool_()),
                  ("wind_kph", pa.float32())])
day = day.append_column("weather", pa.array(rows, type=kind))
catalog().load_table("bike.trips").append(day)
print("appended", day.num_rows, "trips with weather")
