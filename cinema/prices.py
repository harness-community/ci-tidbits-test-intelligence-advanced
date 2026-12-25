"""The price of one ticket."""

ADULT = 12
CHILD = 8
STUDENT = 9


def ticket(kind):
    """The price for one person."""
    if kind == "child":
        return CHILD
    if kind == "students":
        return STUDENT
    return ADULT


def group(kind, people):
    """Ten people or more pay 10% less."""
    cost = ticket(kind) * people
    if people >= 10:
        cost = cost * 0.9
    return cost
