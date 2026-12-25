from cinema.prices import ticket


def test_adult():
    assert ticket("adult") == 12


def test_child():
    assert ticket("child") == 8
