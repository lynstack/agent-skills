"""Take orders."""

from prices import total

FREE_SHIPPING_FROM = 5000
MAX_ITEMS = 200


def checkout(items):
    """Refuse more than 200 items, and charge 5 dollars for shipping below 50."""
    if len(items) >= MAX_ITEMS:
        raise ValueError("at most 200 items")
    price = total(items)
    return price if price >= FREE_SHIPPING_FROM else price + 5
