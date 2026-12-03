from pyiceberg.catalog import load_catalog

from lake import catalog

old = catalog()
rest = load_catalog("rest", type="rest", uri="http://localhost:8181")

for name in ("bike.trips", "bike.stations", "bike.daily_revenue"):
    location = old.load_table(name).metadata_location
    table = rest.register_table(name, location)
    print(name, table.scan().count(), "rows")
