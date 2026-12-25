from cinema.total import total


def test_family():
    assert total(["adult", "adult", "child"], ["popcorn"]) == 38


def test_no_snacks():
    assert total(["adult"], []) == 12
