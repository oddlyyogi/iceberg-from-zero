import sys

from lake import catalog

EXPECTED = {
    "trip_id": "long",
    "started_at": "timestamptz",
    "duration_s": "long",
    "fare_usd": "decimal(8, 2)",
}

table = catalog().load_table("bike.trips")
ref = sys.argv[1] if len(sys.argv) > 1 else "main"
snap = table.snapshot_by_name(ref)
schema = table.schemas()[snap.schema_id]
fields = {f.name: f for f in schema.fields}
problems = []
for name, kind in EXPECTED.items():
    field = fields.get(name)
    actual = str(field.field_type) if field else "missing"
    if actual != kind:
        problems.append(f"{name}: expected {kind}, found {actual}")
print(ref, "OK" if not problems else problems)
sys.exit(1 if problems else 0)
