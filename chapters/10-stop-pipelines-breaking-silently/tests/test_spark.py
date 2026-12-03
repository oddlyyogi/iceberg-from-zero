import uuid

import pytest
from pyiceberg.catalog import load_catalog

pytestmark = [pytest.mark.spark, pytest.mark.rest]


def test_spark_and_pyiceberg_agree(rest_uri):
    from spark import session
    spark = session("smoke-test")
    name = f"lake.ci.smoke_{uuid.uuid4().hex[:8]}"
    spark.sql("CREATE NAMESPACE IF NOT EXISTS lake.ci")
    spark.sql(f"CREATE TABLE {name} USING iceberg "
              "AS SELECT id FROM range(1000)")
    try:
        cat = load_catalog("ci", type="rest", uri=rest_uri)
        assert cat.load_table(name[5:]).scan().count() == 1000
    finally:
        spark.sql(f"DROP TABLE {name} PURGE")
