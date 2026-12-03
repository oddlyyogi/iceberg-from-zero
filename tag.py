import sys

from lake import catalog

table = catalog().load_table("bike.trips")
name = sys.argv[1]
if len(sys.argv) > 2:
    sid = int(sys.argv[2])
else:
    sid = table.current_snapshot().snapshot_id
table.manage_snapshots().create_tag(sid, name).commit()
print("tagged", sid, "as", name)
