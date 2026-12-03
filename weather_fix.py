from pyiceberg.types import DoubleType

from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_schema() as update:
    update.rename_column(("weather", "rain"), "raining")
    update.update_column(("weather", "temp_c"), field_type=DoubleType())
print(table.schema().find_field("weather"))
