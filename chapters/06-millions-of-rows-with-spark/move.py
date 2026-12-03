from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_schema() as update:
    update.move_after("rider_age", "rider_id")
    update.move_first("started_at")
print([f.name for f in table.schema().fields][:6])
