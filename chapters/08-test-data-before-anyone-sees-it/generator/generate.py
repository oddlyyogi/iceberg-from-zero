"""Seeded bike-share data for the iceberg-from-zero project.

Writes Parquet batches under data/raw/ (never committed; the same seed gives the same rows):
  stations.parquet                    the docking stations
  trips/2026-11-DD.parquet            one file per day of trips (--days 1-30)
  trips_bad/2026-11-DD.parquet        a broken batch: fares in cents and negative durations (--bad DAY)
  trips_v2/2026-12-DD.parquet         upstream schema change: rider_age added, fare renamed fare_usd (--v2 DAY)
  rider_fixes.parquet                 late fare corrections for existing trips (--fixes N)
  year/2026-MM.parquet                a full year at scale for Spark (--year --per-day N)
"""
import argparse, datetime as dt, os, random
from decimal import Decimal
import pyarrow as pa
import pyarrow.parquet as pq

UTC = dt.timezone.utc
DISTRICTS = ["Harbor", "Old Town", "University", "Riverside", "Market", "Hillside"]
STREETS = ["Main St", "Oak Ave", "Pier", "Station Rd", "Park Ln", "Mill St", "Bridge St", "Elm St",
           "Canal St", "Hill Rd", "King St", "Lake Ave"]


def stations(n=120, seed=42):
    r = random.Random(seed)
    rows = []
    for i in range(1, n + 1):
        d = DISTRICTS[(i - 1) % len(DISTRICTS)]
        rows.append({"station_id": i, "name": f"{r.choice(STREETS)} & {r.randint(1, 60)}th",
                     "district": d, "lat": round(40.70 + r.random() * 0.12, 5),
                     "lon": round(-74.02 + r.random() * 0.10, 5), "capacity": r.choice([15, 19, 23, 27, 31])})
    return rows


STATION_SCHEMA = pa.schema([("station_id", pa.int32(), False), ("name", pa.string()), ("district", pa.string()),
                            ("lat", pa.float64()), ("lon", pa.float64()), ("capacity", pa.int32())])
TRIP_SCHEMA = pa.schema([
    ("trip_id", pa.int64(), False), ("bike_id", pa.int32()), ("rider_id", pa.int64()),
    ("start_station", pa.int32()), ("end_station", pa.int32()),
    ("started_at", pa.timestamp("us", tz="UTC")), ("ended_at", pa.timestamp("us", tz="UTC")),
    ("duration_s", pa.int32()), ("distance_m", pa.float32()), ("fare", pa.decimal128(6, 2)),
    ("member", pa.bool_()), ("bike_type", pa.string())])


def trips_for_day(day, n, seed, first_id):
    """n trips that start on `day` (UTC); ids are first_id, first_id + 1, ..."""
    r = random.Random(seed * 1000 + day.toordinal())
    t0 = dt.datetime(day.year, day.month, day.day, tzinfo=UTC)
    rows = []
    for k in range(n):
        hour = r.choices(range(24), weights=[1, 1, 1, 1, 1, 2, 5, 9, 10, 6, 5, 5, 6, 6, 5, 6, 8, 10, 9, 6, 4, 3, 2, 1])[0]
        start = t0 + dt.timedelta(hours=hour, seconds=r.randint(0, 3599))
        dur = max(60, int(r.lognormvariate(6.6, 0.6)))
        electric = r.random() < 0.35
        member = r.random() < 0.7
        fare = Decimal("0.00") if member and dur <= 2700 else Decimal(str(round(1.0 + dur / 60 * (0.26 if electric else 0.17), 2)))
        s = r.randint(1, 120)
        e = s if r.random() < 0.05 else r.randint(1, 120)
        rows.append({"trip_id": first_id + k, "bike_id": r.randint(1000, 4999), "rider_id": r.randint(1, 20000),
                     "start_station": s, "end_station": e, "started_at": start, "ended_at": start + dt.timedelta(seconds=dur),
                     "duration_s": dur, "distance_m": round(dur * r.uniform(2.2, 4.8), 1), "fare": fare.quantize(Decimal("0.01")),
                     "member": member, "bike_type": "electric" if electric else "classic"})
    return rows


def write(rows, schema, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    pq.write_table(pa.Table.from_pylist(rows, schema=schema), path)
    return len(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="data/raw")
    ap.add_argument("--days", default="", help="days of November 2026, e.g. 1-3 or 4")
    ap.add_argument("--per-day", type=int, default=4000)
    ap.add_argument("--bad", type=int, help="write a broken batch for this November day")
    ap.add_argument("--v2", type=int, help="write a December batch with the new upstream schema")
    ap.add_argument("--fixes", type=int, help="write N late fare corrections")
    ap.add_argument("--year", action="store_true", help="a full year of trips, one file per month")
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    total = 0
    if not os.path.exists(os.path.join(a.out, "stations.parquet")):
        total += write(stations(seed=a.seed), STATION_SCHEMA, os.path.join(a.out, "stations.parquet"))
    if a.days:
        lo, _, hi = a.days.partition("-")
        for d in range(int(lo), int(hi or lo) + 1):
            day = dt.date(2026, 11, d)
            total += write(trips_for_day(day, a.per_day, a.seed, d * 100_000), TRIP_SCHEMA, os.path.join(a.out, "trips", f"{day}.parquet"))
    if a.bad:
        day = dt.date(2026, 11, a.bad)
        rows = trips_for_day(day, a.per_day, a.seed, a.bad * 100_000)
        for x in rows:   # the upstream bug: fares in cents, and the clock of some docks ran backwards
            x["fare"] = (x["fare"] * 100).quantize(Decimal("0.01"))
            if x["trip_id"] % 10 == 0: x["duration_s"] = -x["duration_s"]
        total += write(rows, TRIP_SCHEMA, os.path.join(a.out, "trips_bad", f"{day}.parquet"))
    if a.v2:
        day = dt.date(2026, 12, a.v2)
        r = random.Random(a.seed + a.v2)
        rows = trips_for_day(day, a.per_day, a.seed, 3_000_000 + a.v2 * 100_000)
        for x in rows:
            x["fare_usd"] = x.pop("fare"); x["rider_age"] = r.randint(16, 80)
        fields = [f if f.name != "fare" else pa.field("fare_usd", pa.decimal128(6, 2)) for f in TRIP_SCHEMA] + [pa.field("rider_age", pa.int32())]
        total += write(rows, pa.schema(fields), os.path.join(a.out, "trips_v2", f"{day}.parquet"))
    if a.fixes:
        r = random.Random(a.seed + 7)
        rows = [{"trip_id": d * 100_000 + r.randrange(a.per_day), "fare": Decimal(str(round(r.uniform(0.5, 9.0), 2)))}
                for d in (r.randint(1, 3) for _ in range(a.fixes))]
        total += write(rows, pa.schema([("trip_id", pa.int64(), False), ("fare", pa.decimal128(6, 2))]), os.path.join(a.out, "rider_fixes.parquet"))
    if a.year:
        for m in range(1, 13):
            rows = []
            for d in range(1, 32):
                try: day = dt.date(2026, m, d)
                except ValueError: break
                rows += trips_for_day(day, a.per_day, a.seed, 10_000_000 + day.timetuple().tm_yday * 100_000)
            total += write(rows, TRIP_SCHEMA, os.path.join(a.out, "year", f"2026-{m:02d}.parquet"))
    print(f"wrote {total:,} rows to {a.out}/")


if __name__ == "__main__":
    main()
