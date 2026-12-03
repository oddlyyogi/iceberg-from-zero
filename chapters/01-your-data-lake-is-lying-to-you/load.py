import sys

import pyarrow.parquet as pq

from lake import catalog

trips = catalog().load_table("bike.trips")
for path in sys.argv[1:]:
    batch = pq.read_table(path)
    trips.append(batch)
    total = trips.current_snapshot().summary["total-records"]
    print(path, batch.num_rows, "rows, table now", total)
