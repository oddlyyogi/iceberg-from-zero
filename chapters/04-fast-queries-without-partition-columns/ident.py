from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_schema() as update:
    update.set_identifier_fields("trip_id")
print(table.schema().identifier_field_ids)
