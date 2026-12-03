from lake import catalog

table = catalog().load_table("bike.trips")
files = lambda: {f["file_path"] for f in table.inspect.files().to_pylist()}
before = files()

with table.update_schema() as update:
    update.rename_column("fare", "fare_usd")

print(table.schema().find_field("fare_usd"))
print("files rewritten:", len(before ^ files()))
print("snapshots:", len(table.snapshots()))
