import sys

from lake import catalog

rider = int(sys.argv[1])
table = catalog().load_table("bike.trips")
table.delete(f"rider_id == {rider}")
summary = table.current_snapshot().summary
keep = ("deleted-data-files", "added-data-files", "deleted-records")
counts = {k: summary[k] for k in keep if k in summary.additional_properties}
print(summary.operation.value, counts)
