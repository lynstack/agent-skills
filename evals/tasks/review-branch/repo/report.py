"""The figures of the day, mailed to the owner."""

from prices import top, total


def daily(items):
    best = ", ".join(item["name"] for item in top(items, 3))
    return f"Sold for {total(items)} dollars. First sale: {items[0]['name']}. Best: {best}."
