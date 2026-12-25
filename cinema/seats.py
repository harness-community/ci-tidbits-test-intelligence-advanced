"""Finds free seats."""


def free(row, taken):
    """The seats in a row that nobody has booked."""
    return [seat for seat in row if seat not in taken]


def together(row, taken, people):
    """The first seats next to each other, or an empty list."""
    for start in range(len(row) - people + 1):
        seats = row[start:start + people]
        if free(seats, taken) == seats:
            return seats
    return []
