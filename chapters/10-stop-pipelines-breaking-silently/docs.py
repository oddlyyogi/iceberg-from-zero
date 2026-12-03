from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_schema() as update:
    update.update_column("bike_type", doc="classic or electric")
    update.update_column("fare_usd", doc="price paid, in US dollars")
print(table.schema().find_field("bike_type"))
loud = table.scan(selected_fields=("FARE_USD",), case_sensitive=False)
print(loud.to_arrow().schema)
