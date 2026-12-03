from pyiceberg.types import BooleanType, FloatType, NestedField, StructType

from lake import catalog

table = catalog().load_table("bike.trips")
weather = StructType(
    NestedField(1, "temp_c", FloatType(), required=False),
    NestedField(2, "rain", BooleanType(), required=False),
)
with table.update_schema() as update:
    update.add_column("weather", weather, doc="conditions at trip start")
with table.update_schema() as update:
    update.add_column(("weather", "wind_kph"), FloatType())
print(table.schema().find_field("weather"))
