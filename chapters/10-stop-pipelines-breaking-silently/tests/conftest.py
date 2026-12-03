import datetime as dt
import urllib.request

import pyarrow as pa
import pytest
from pyiceberg.catalog.sql import SqlCatalog

from generator.generate import TRIP_SCHEMA, trips_for_day


def make_batch(n=200, bad=False, day=1):
    rows = trips_for_day(dt.date(2026, 11, day), n, 42, day * 100_000)
    if bad:
        for row in rows:
            row["fare"] = row["fare"] * 100
            row["duration_s"] = -row["duration_s"]
    batch = pa.Table.from_pylist(rows, schema=TRIP_SCHEMA)
    return batch.rename_columns({"fare": "fare_usd"})


@pytest.fixture
def batch():
    return make_batch


@pytest.fixture
def catalog(tmp_path):
    cat = SqlCatalog("test", uri=f"sqlite:///{tmp_path}/catalog.db",
                     warehouse=f"file://{tmp_path}/warehouse")
    cat.create_namespace("bike")
    return cat


@pytest.fixture
def trips(catalog):
    table = catalog.create_table("bike.trips", schema=make_batch().schema)
    table.append(make_batch())
    return table


@pytest.fixture(scope="session")
def rest_uri():
    uri = "http://localhost:8181"
    try:
        urllib.request.urlopen(f"{uri}/v1/config", timeout=2)
    except OSError:
        pytest.skip("no rest catalog at " + uri)
    return uri
