from pyiceberg.transforms import BucketTransform, HourTransform

from lake import catalog

table = catalog().load_table("bike.trips")
with table.update_spec() as update:
    update.remove_field("day")
    update.add_field("started_at", HourTransform(), "hour")
    update.add_field("start_station", BucketTransform(16), "station_bucket")
print(table.spec())
