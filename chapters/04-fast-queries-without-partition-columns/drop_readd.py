from pyiceberg.types import IntegerType

from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_schema() as update:
    update.delete_column("rider_age")
with table.update_schema() as update:
    update.add_column("rider_age", IntegerType())
print(table.schema().find_field("rider_age"))
ages = table.scan(selected_fields=("rider_age",)).to_arrow()["rider_age"]
print("trips with an age:", len(ages) - ages.null_count)
