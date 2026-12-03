import subprocess
import sys

from lake import catalog

path, tag = sys.argv[1], sys.argv[2]
table = catalog().load_table("bike.trips")
before = table.current_snapshot().snapshot_id
subprocess.run([sys.executable, "load.py", path], check=True)
ok = subprocess.run([sys.executable, "check.py"]).returncode == 0
table.refresh()
ops = table.manage_snapshots()
if ok:
    ops.create_tag(table.current_snapshot().snapshot_id, tag).commit()
    print("published and tagged", tag)
else:
    ops.rollback_to_snapshot(before).commit()
    sys.exit("check failed: rolled back to " + str(before))
