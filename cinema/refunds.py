"""How much money goes back when someone cancels."""


def refund(paid, hours_left):
    """All of it a day before, half on the same day, nothing after the start."""
    if hours_left >= 24:
        return paid
    if hours_left > 0:
        return paid / 2
    return 0
