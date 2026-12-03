import duckdb

RULES = {
    "negative or zero duration": "duration_s <= 0",
    "fare of 100 or more": "fare_usd >= 100",
}


def problems(data):
    found = {}
    for name, cond in RULES.items():
        q = f"SELECT count(*) FROM data WHERE {cond}"
        found[name] = duckdb.sql(q).fetchall()[0][0]
    return found
