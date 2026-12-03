from wap import publish


def test_good_night_is_published(trips, batch):
    ok, _ = publish(trips, batch(day=2), "nov-02-good")
    assert ok
    tagged = trips.snapshot_by_name("nov-02-good")
    assert tagged.snapshot_id == trips.current_snapshot().snapshot_id
    assert trips.scan().count() == 400


def test_bad_night_never_reaches_main(trips, batch):
    main = trips.current_snapshot().snapshot_id
    ok, found = publish(trips, batch(bad=True, day=2), "nov-02-good")
    assert not ok
    assert trips.current_snapshot().snapshot_id == main
    assert trips.scan().count() == 200
    assert trips.snapshot_by_name("audit") is None
