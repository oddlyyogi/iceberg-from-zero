from lake import catalog

table = catalog().load_table("bike.trips")
week_ms = 7 * 24 * 60 * 60 * 1000
with table.transaction() as tx:
    tx.set_properties({
        "history.expire.max-snapshot-age-ms": str(week_ms),
        "history.expire.min-snapshots-to-keep": "10",
    })
day_ms = 24 * 60 * 60 * 1000
sid = table.current_snapshot().snapshot_id
ops = table.manage_snapshots()
ops.create_tag(sid, "scratch", max_ref_age_ms=day_ms).commit()
