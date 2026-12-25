from cinema.snacks import snacks


def test_popcorn():
    assert snacks(["popcorn"]) == 6


def test_popcorn_and_drink():
    assert snacks(["popcorn", "drink"]) == 9
