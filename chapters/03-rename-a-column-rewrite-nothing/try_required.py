from pyiceberg.types import StringType

from lake import catalog

table = catalog().load_table("bike.trips")
def make_required(u):
    u.update_column("bike_id", required=True)

def add_required(u):
    u.add_column("note", StringType(), required=True)

for attempt in (make_required, add_required):
    try:
        with table.update_schema() as update:
            attempt(update)
    except ValueError as err:
        print(attempt.__name__, "->", err)
