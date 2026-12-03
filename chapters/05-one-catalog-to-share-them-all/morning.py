import datetime as dt

import pyarrow.compute as pc
import pyarrow.parquet as pq

from lake import catalog

table = catalog().load_table("bike.trips")
day4 = pq.read_table("data/raw/trips/2026-11-04.parquet")
noon = dt.datetime(2026, 11, 4, 12, tzinfo=dt.timezone.utc)
morning = day4.filter(pc.less(day4["started_at"], noon))
where = ("started_at >= '2026-11-04T00:00:00+00:00' and "
         "started_at < '2026-11-04T12:00:00+00:00'")
table.overwrite(morning, overwrite_filter=where)
keep = ("added-records", "deleted-records", "total-records")
for snap in table.snapshots()[-2:]:
    s = snap.summary
    counts = {k: s[k] for k in keep if k in s.additional_properties}
    print(s.operation.value, counts)
