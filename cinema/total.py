"""Adds up one booking."""

from cinema.prices import ticket
from cinema.snacks import snacks


def total(people, order):
    """The tickets and the snacks together."""
    return sum(ticket(person) for person in people) + snacks(order)
