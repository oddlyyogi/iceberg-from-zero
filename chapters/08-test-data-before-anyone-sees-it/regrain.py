from pyiceberg.transforms import BucketTransform, DayTransform

from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_spec() as update:
    update.remove_field("hour")
    update.remove_field("station_bucket")
    update.add_field("started_at", DayTransform(), "day")
    update.add_field("start_station", BucketTransform(4), "station_bucket4")
where = ("started_at >= '2026-11-10T00:00:00+00:00' and "
         "started_at < '2026-11-11T00:00:00+00:00'")
busy = table.scan(row_filter=where).to_arrow()
table.overwrite(busy, overwrite_filter=where)
print(table.spec())
