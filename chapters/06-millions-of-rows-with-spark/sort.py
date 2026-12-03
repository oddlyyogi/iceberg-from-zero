from pyiceberg.transforms import IdentityTransform

from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_sort_order() as update:
    update.asc("start_station", IdentityTransform())
print(table.sort_order())
