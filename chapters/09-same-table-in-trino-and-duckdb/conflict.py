from lake import catalog

a = catalog().load_table("bike.trips")
b = catalog().load_table("bike.trips")
day = ("started_at >= '2026-11-11T00:00:00+00:00' and "
       "started_at < '2026-11-12T00:00:00+00:00'")
a.delete(f"{day} and member == false and duration_s > 3600")
print("A deleted, rows now:", a.scan().count())
try:
    b.delete(f"{day} and fare_usd == 0")
    print("B deleted too, rows now:", b.scan().count())
except Exception as err:
    print("B refused:", type(err).__name__, err)
