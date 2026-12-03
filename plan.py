import sys
from collections import Counter

from lake import catalog

day = sys.argv[1]
where = (f"started_at >= '{day}T00:00:00+00:00' and "
         f"started_at < '{day}T23:59:59.999999+00:00'")
table = catalog().load_table("bike.trips")
tasks = list(table.scan(row_filter=where).plan_files())
specs = Counter(t.file.spec_id for t in tasks)
kb = sum(t.file.file_size_in_bytes for t in tasks) // 1000
total = len(table.inspect.files())
print(f"{day}: read {len(tasks)} of {total} files, {kb} kB,",
      f"by spec {dict(specs)}")
