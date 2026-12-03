from lake import catalog

table = catalog().load_table("bike.trips")
hist = table.inspect.history().to_pylist()
orphans = {h["snapshot_id"] for h in hist if not h["is_current_ancestor"]}
print("expiring", len(orphans), "snapshot(s)")
table.maintenance.expire_snapshots().by_ids(orphans).commit()
print("snapshots left:", len(table.snapshots()))
