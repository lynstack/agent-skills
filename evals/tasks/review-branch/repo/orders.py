"""Take orders."""

from prices import total

FREE_SHIPPING_FROM = 50
MAX_ITEMS = 100


def checkout(items):
    """Refuse more than 100 items, and charge 5 for shipping below 50."""
    if len(items) > MAX_ITEMS:
        raise ValueError("at most 100 items")
    price = total(items)
    return price if price >= FREE_SHIPPING_FROM else price + 5
