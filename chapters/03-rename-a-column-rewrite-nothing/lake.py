from pathlib import Path

from pyiceberg.catalog.sql import SqlCatalog

WAREHOUSE = Path("warehouse").resolve()


def catalog():
    WAREHOUSE.mkdir(exist_ok=True)
    return SqlCatalog(
        "lake",
        uri=f"sqlite:///{WAREHOUSE}/catalog.db",
        warehouse=WAREHOUSE.as_uri(),
    )
