from datetime import datetime, timezone

from lake import catalog

table = catalog().load_table("bike.trips")
before = len(table.snapshots())
ms = table.current_snapshot().timestamp_ms
cutoff = datetime.fromtimestamp(ms / 1000, tz=timezone.utc)
table.maintenance.expire_snapshots().older_than(cutoff).commit()
print("snapshots:", before, "->", len(table.snapshots()))
print("kept by refs:", sorted(table.refs()))
