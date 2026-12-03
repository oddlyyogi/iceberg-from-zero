import json
from pathlib import Path

from lake import catalog

trips = catalog().load_table("bike.trips")
path = trips.metadata_location.removeprefix("file://")
meta = json.loads(Path(path).read_text())
print("file:", Path(path).name)
keys = ("format-version", "last-sequence-number", "current-snapshot-id")
for key in keys:
    print(f"{key}: {meta[key]}")
for s in meta["snapshots"]:
    added = s["summary"]["added-records"]
    ml = Path(s["manifest-list"]).name
    print(s["sequence-number"], s["summary"]["operation"], added, ml)
print("last-column-id:", meta["last-column-id"])
print("partition-specs:", meta["partition-specs"])
print("refs:", list(meta["refs"]))
