import pytest

from lake import catalog
from quality import problems

pytestmark = pytest.mark.lake
EXPECTED = {
    "trip_id": "long",
    "started_at": "timestamptz",
    "duration_s": "long",
    "fare_usd": "decimal(8, 2)",
}


@pytest.fixture(scope="module")
def trips(rest_uri):
    return catalog().load_table("bike.trips")


def test_main_passes_quality(trips):
    cols = ("trip_id", "duration_s", "fare_usd")
    data = trips.scan(selected_fields=cols).to_arrow()
    assert not any(problems(data).values())


def test_schema_contract(trips):
    actual = {f.name: str(f.field_type) for f in trips.schema().fields}
    for name, kind in EXPECTED.items():
        assert actual.get(name) == kind, name


def test_published_tags_exist(trips):
    for tag in ("nov-03-good", "nov-12-good", "report_2026_11"):
        assert trips.snapshot_by_name(tag) is not None, tag


def test_copy_on_write_table_has_no_delete_files(trips):
    files = trips.inspect.files().column("content").to_pylist()
    assert files.count(1) == 0
