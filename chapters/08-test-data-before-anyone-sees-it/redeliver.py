import pyarrow.parquet as pq

from lake import catalog

table = catalog().load_table("bike.trips")
day3 = pq.read_table("data/raw/trips/2026-11-03.parquet")
where = ("started_at >= '2026-11-03T00:00:00+00:00' and "
         "started_at < '2026-11-04T00:00:00+00:00'")
table.overwrite(day3, overwrite_filter=where,
                snapshot_properties={"source-file": "2026-11-03.parquet"})
keep = ("added-records", "deleted-records", "total-records")
for snap in table.snapshots()[-2:]:
    s = snap.summary
    counts = {k: s[k] for k in keep if k in s.additional_properties}
    print(s.operation.value, counts)
