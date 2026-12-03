from pyiceberg.types import IntegerType

from lake import catalog

table = catalog().load_table("bike.trips")
for column in ("rider_id", "bike_type"):
    try:
        with table.update_schema() as update:
            update.update_column(column, field_type=IntegerType())
    except Exception as err:
        print(type(err).__name__, "-", err)
