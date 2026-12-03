import pyarrow.compute as pc

from lake import catalog

table = catalog().load_table("bike.trips")
now = table.current_snapshot()
before = table.snapshot_by_id(now.parent_snapshot_id)

for name, snap in (("before", before), ("now", now)):
    rows = table.scan(snapshot_id=snap.snapshot_id).count()
    fares = table.scan(snapshot_id=snap.snapshot_id).to_arrow()["fare"]
    print(name, rows, "rows, revenue", pc.sum(fares).as_py())

moment = before.timestamp_ms + 1
then = table.snapshot_as_of_timestamp(moment)
print("as of", moment, "->", then.snapshot_id == before.snapshot_id)
