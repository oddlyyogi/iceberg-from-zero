import subprocess
import sys

import pyarrow.parquet as pq

from lake import catalog

path, tag = sys.argv[1], sys.argv[2]
table = catalog().load_table("bike.trips")
main = table.current_snapshot().snapshot_id
table.manage_snapshots().create_branch(main, "audit").commit()
batch = pq.read_table(path)
if "fare" in batch.column_names:
    batch = batch.rename_columns({"fare": "fare_usd"})
table.append(batch, branch="audit")
audit = table.snapshot_by_name("audit").snapshot_id
print("main:", main, "audit:", audit)
check = [sys.executable, "check.py", str(audit)]
ok = subprocess.run(check).returncode == 0
ops = table.manage_snapshots()
if ok:
    ops.set_current_snapshot(snapshot_id=audit).create_tag(audit, tag)
    print("published", audit, "as", tag)
else:
    print("check failed: main stays at", main)
ops.remove_branch("audit").commit()
sys.exit(0 if ok else 1)
