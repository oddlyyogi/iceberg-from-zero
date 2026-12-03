from pyiceberg.types import DecimalType, DoubleType, LongType

from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_schema() as update:
    update.update_column("duration_s", field_type=LongType())
    update.update_column("distance_m", field_type=DoubleType())
    update.update_column("fare_usd", field_type=DecimalType(8, 2))
for name in ("duration_s", "distance_m", "fare_usd"):
    print(table.schema().find_field(name))
