from quality import problems


def test_good_batch_has_no_problems(batch):
    assert problems(batch()) == {
        "negative or zero duration": 0,
        "fare of 100 or more": 0,
    }


def test_bad_batch_is_caught(batch):
    found = problems(batch(bad=True))
    assert found["negative or zero duration"] == 200
    assert found["fare of 100 or more"] == 53
