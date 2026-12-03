import sys

from pathlib import Path
import pyarrow.parquet as pq

from lake import catalog

trips = catalog().load_table("bike.trips")
for path in sys.argv[1:]:
    batch = pq.read_table(path)
    source = {"source-file": Path(path).name}
    trips.append(batch, snapshot_properties=source)
    total = trips.current_snapshot().summary["total-records"]
    print(path, batch.num_rows, "rows, table now", total)
