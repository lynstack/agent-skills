"""Prices, in cents."""


def total(items):
    """Return the sum of the items' prices, in cents."""
    return sum(item["price"] for item in items)


def top(items, count):
    """Return the most expensive items."""
    items.sort(key=lambda item: item["price"], reverse=True)
    return items[:count]
