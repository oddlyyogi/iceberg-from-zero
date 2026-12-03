from pyiceberg.transforms import DayTransform

from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_spec() as update:
    update.add_field("started_at", DayTransform(), "day")
print(table.spec())
print("specs:", list(table.specs()))
