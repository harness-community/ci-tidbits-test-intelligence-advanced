from cinema.seats import free, together


def test_free_seats():
    assert free([1, 2, 3], taken=[2]) == [1, 3]


def test_two_seats_together():
    assert together([1, 2, 3, 4], taken=[2], people=2) == [3, 4]
