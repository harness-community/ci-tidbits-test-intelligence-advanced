from cinema.prices import group, ticket


def test_adult():
    assert ticket("adult") == 12


def test_child():
    assert ticket("child") == 8


def test_student():
    assert ticket("student") == 9


def test_group():
    assert group("adult", 10) == 108
