"""The price of popcorn and drinks."""

PRICES = {"popcorn": 6, "drink": 4}


def snacks(order):
    """A popcorn and a drink together cost 1 less."""
    cost = sum(PRICES[item] for item in order)
    if "popcorn" in order and "drink" in order:
        cost -= 1
    return cost
