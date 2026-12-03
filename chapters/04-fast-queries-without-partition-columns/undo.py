from lake import catalog

table = catalog().load_table("bike.trips")
good = table.snapshot_by_name("nov-03-good")
bad = table.current_snapshot()
print("before:", table.scan().count())

table.manage_snapshots().rollback_to_snapshot(good.snapshot_id).commit()
print("after rollback:", table.scan().count())

try:
    table.manage_snapshots().rollback_to_snapshot(bad.snapshot_id).commit()
except ValueError as err:
    print("refused:", err)
