from cinema.refunds import refund


def test_day_before():
    assert refund(20, hours_left=30) == 20


def test_same_day():
    assert refund(20, hours_left=3) == 10
