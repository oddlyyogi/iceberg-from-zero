# Apache Iceberg from Zero: iceberg-from-zero

[![ci](https://github.com/oddlyyogi/iceberg-from-zero/actions/workflows/ci.yml/badge.svg)](https://github.com/oddlyyogi/iceberg-from-zero/actions/workflows/ci.yml)

The code for the **Apache Iceberg** video course. One project, a small **bike-share lakehouse**, grows chapter by
chapter: a folder of Parquet files becomes an Iceberg table with PyIceberg, then gains snapshots and rollback, schema
and partition evolution, a shared REST catalog, Spark at five million rows, row-level fixes, write-audit-publish and
maintenance, Trino and DuckDB on the same tables with format version 3, and finally tests and CI.

The root of this repository is the latest finished project. Each chapter's finished project is in [`chapters/`](chapters).
Generated data (`data/`), the local warehouse with its tables and catalog (`warehouse/`) and the Spark runtime jar
(`jars/`) are not committed; the generator recreates the same data every time from a fixed seed.

| # | Chapter | Folder |
|---|---------|--------|
| 1 | Your Data Lake Is Lying to You | [chapters/01-your-data-lake-is-lying-to-you](chapters/01-your-data-lake-is-lying-to-you) |
| 2 | Undo Yesterday's Bad Load | [chapters/02-undo-yesterdays-bad-load](chapters/02-undo-yesterdays-bad-load) |
| 3 | Rename a Column, Rewrite Nothing | [chapters/03-rename-a-column-rewrite-nothing](chapters/03-rename-a-column-rewrite-nothing) |
| 4 | Fast Queries Without Partition Columns | [chapters/04-fast-queries-without-partition-columns](chapters/04-fast-queries-without-partition-columns) |
| 5 | One Catalog to Share Them All | [chapters/05-one-catalog-to-share-them-all](chapters/05-one-catalog-to-share-them-all) |
| 6 | Millions of Rows with Spark | [chapters/06-millions-of-rows-with-spark](chapters/06-millions-of-rows-with-spark) |
| 7 | Fix One Row in Five Million | [chapters/07-fix-one-row-in-five-million](chapters/07-fix-one-row-in-five-million) |
| 8 | Test Data Before Anyone Sees It | [chapters/08-test-data-before-anyone-sees-it](chapters/08-test-data-before-anyone-sees-it) |
| 9 | Same Table in Trino and DuckDB | [chapters/09-same-table-in-trino-and-duckdb](chapters/09-same-table-in-trino-and-duckdb) |
| 10 | Stop Pipelines Breaking Silently | [chapters/10-stop-pipelines-breaking-silently](chapters/10-stop-pipelines-breaking-silently) |

## Run it

```bash
python3.12 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python generator/generate.py --days 1-3        # writes data/raw/
docker compose up -d rest                      # the Iceberg REST catalog on localhost:8181
python -m pytest -m "not lake"                 # unit, REST and Spark tests (Spark needs Java 21 and the jar in jars/)
```

Each chapter's scripts are run in the order shown in its video. The Spark chapters need the Iceberg Spark runtime
`iceberg-spark-runtime-4.1_2.13-1.12.0.jar` from Maven Central in `jars/`; the workflow in
`.github/workflows/ci.yml` shows the exact download.

## Versions

PyIceberg 0.12.0, PyArrow 26.0.1, DuckDB 2.0.1, Apache Spark 4.1.4 with Iceberg 1.12.0, Trino 484,
apache/iceberg-rest-fixture, pytest 9.2.0, Python 3.12, Java 21.

## License

MIT
