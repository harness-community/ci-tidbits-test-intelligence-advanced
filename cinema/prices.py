"""The price of one ticket."""

ADULT = 12
CHILD = 8


def ticket(kind):
    """The price for one person."""
    if kind == "child":
        return CHILD
    return ADULT
