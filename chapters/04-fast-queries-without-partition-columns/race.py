import pyarrow.parquet as pq
from pyiceberg.exceptions import CommitFailedException
from pyiceberg.types import StringType

from lake import catalog

cat = catalog()
a = cat.load_table("bike.trips")
b = cat.load_table("bike.trips")
rows = pq.read_table("data/raw/trips/2026-11-01.parquet").slice(0, 10)
print("before:", a.scan().count())

a.append(rows)
print("A appended")
b.append(rows)
print("B appended, total:", cat.load_table("bike.trips").scan().count())

with a.update_schema() as change:
    change.add_column("note", StringType())
try:
    with b.update_schema() as change:
        change.add_column("comment", StringType())
except CommitFailedException as err:
    print("B refused:", err)
