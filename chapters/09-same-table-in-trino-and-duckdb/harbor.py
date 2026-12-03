import pyarrow.compute as pc
import pyarrow.parquet as pq

from lake import catalog

rows = pq.read_table("data/raw/stations.parquet")
harbor = rows.filter(pc.equal(rows["district"], "Harbor")).slice(0, 15)
stations = catalog().load_table("bike.stations")
stations.dynamic_partition_overwrite(harbor)
print("stations now:", stations.scan().count())
