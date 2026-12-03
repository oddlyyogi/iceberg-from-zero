from lake import catalog

table = catalog().load_table("bike.trips")
specs = table.inspect.files()["spec_id"].to_pylist()
print("files in spec 0:", specs.count(0))
data = table.scan().to_arrow()
table.overwrite(data)
files = table.inspect.files()
specs = set(files["spec_id"].to_pylist())
print("files now:", len(files), "specs used:", specs)
