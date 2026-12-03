from lake import catalog

trips = catalog().load_table("bike.trips")
with trips.transaction() as tx:
    tx.set_properties(owner="bike-data-team", comment="one row per rental")
print(trips.properties)
print("snapshots:", len(trips.snapshots()))
print(trips.metadata_location.split("/")[-1])
