from lake import catalog

table = catalog().load_table("bike.trips")
hist = table.inspect.history().to_pylist()
bad = next(h["snapshot_id"] for h in hist if not h["is_current_ancestor"])

table.manage_snapshots().set_current_snapshot(snapshot_id=bad).commit()
print("set to bad:", table.scan().count())
ops = table.manage_snapshots()
ops.set_current_snapshot(ref_name="nov-03-good").commit()
print("set to tag:", table.scan().count())
