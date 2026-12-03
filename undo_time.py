from lake import catalog

table = catalog().load_table("bike.trips")
first_of_two = table.snapshots()[-2]
moment = first_of_two.timestamp_ms - 1
table.manage_snapshots().rollback_to_timestamp(moment).commit()
hist = table.inspect.history().to_pylist()
print("current chain:", sum(h["is_current_ancestor"] for h in hist))
