import json
import os
import shutil

import pyarrow.parquet as pq

from lake import catalog

cat = catalog()
os.makedirs("data/imported", exist_ok=True)
src = shutil.copy("data/raw/trips/2026-11-01.parquet", "data/imported/")
table = cat.create_table("bike.imported", schema=pq.read_schema(src))
table.add_files([os.path.abspath(src)])
with table.update_schema() as update:
    update.rename_column("fare", "fare_usd")
print(table.scan(selected_fields=("fare_usd",)).to_arrow()["fare_usd"][:3])
mapping = json.loads(table.properties["schema.name-mapping.default"])
print(mapping[9])
