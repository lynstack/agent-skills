"""Prices, in whole units of the currency."""


def total(items):
    """Return the sum of the items' prices."""
    return sum(item["price"] for item in items)


def top(items, count):
    """Return the most expensive items."""
    return sorted(items, key=lambda item: item["price"], reverse=True)[:count]
