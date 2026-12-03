from lake import catalog

old = catalog()
for name in ("bike.trips", "bike.stations", "bike.daily_revenue"):
    old.drop_table(name)
print("left in the SQL catalog:", old.list_tables("bike"))
