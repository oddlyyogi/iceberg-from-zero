import sys

from lake import catalog
from quality import problems

table = catalog().load_table("bike.trips")
sid = int(sys.argv[1]) if len(sys.argv) > 1 else None
cols = ("trip_id", "duration_s", "fare_usd")
data = table.scan(snapshot_id=sid, selected_fields=cols).to_arrow()
found = problems(data)
for name, n in found.items():
    print(f"{name}: {n}")
sys.exit(1 if any(found.values()) else 0)
