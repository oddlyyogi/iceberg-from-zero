from pyiceberg.exceptions import CommitFailedException
from pyiceberg.types import StringType

from lake import catalog

a = catalog().load_table("bike.trips")
b = catalog().load_table("bike.trips")
with a.update_schema() as change:
    change.add_column("note", StringType())
try:
    with b.update_schema() as change:
        change.add_column("memo", StringType())
except CommitFailedException as err:
    print("B refused:", err)
