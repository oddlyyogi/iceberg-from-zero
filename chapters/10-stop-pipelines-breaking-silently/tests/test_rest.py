import uuid

import pytest
from pyiceberg.catalog import load_catalog

from wap import publish

pytestmark = pytest.mark.rest


@pytest.fixture(scope="module")
def rest(rest_uri):
    cat = load_catalog("ci", type="rest", uri=rest_uri)
    cat.create_namespace_if_not_exists("ci")
    return cat


def test_wap_through_rest(rest, batch):
    name = f"ci.trips_{uuid.uuid4().hex[:8]}"
    table = rest.create_table(name, schema=batch().schema)
    try:
        table.append(batch())
        ok, _ = publish(table, batch(bad=True, day=2), "nov-02-good")
        assert not ok
        assert table.scan().count() == 200
    finally:
        rest.purge_table(name)
