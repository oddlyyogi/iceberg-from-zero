from pyiceberg.schema import Schema
from pyiceberg.types import DateType, DecimalType, NestedField
from pyiceberg.view import SQLViewRepresentation, ViewVersion

from lake import catalog

schema = Schema(
    NestedField(1, "day", DateType(), required=False),
    NestedField(2, "revenue", DecimalType(38, 2), required=False),
)
sql = "SELECT day, revenue FROM bike.daily_revenue WHERE revenue > 5000"
rep = SQLViewRepresentation(type="sql", sql=sql, dialect="duckdb")
version = ViewVersion(version_id=1, schema_id=0, timestamp_ms=0,
                      summary={"engine-name": "pyiceberg"},
                      representations=[rep], default_namespace=["bike"])
cat = catalog()
cat.create_view("bike.good_days", schema=schema, view_version=version)
print(cat.list_views("bike"))
