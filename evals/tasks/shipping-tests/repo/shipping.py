"""What it costs to ship an order."""

from datetime import date
from decimal import ROUND_HALF_UP, Decimal

TIERS = [(1, Decimal("4.90")), (5, Decimal("7.90")), (30, Decimal("14.90"))]
FREE_FROM = Decimal("50")
FREE_UP_TO_KG = 20
EXPRESS_FACTOR = Decimal("1.75")
HOME = "VN"
ABROAD_SURCHARGE = Decimal("12")


class CannotShip(Exception):
    """The order can't be shipped: it weighs nothing or too much."""


def shipping(weight_kg, country, subtotal, today, express=False, coupon=None):
    """Return the price of shipping.

    Orders at home from 50 up to 20 kg ship free, except express ones. A coupon is a pair of a
    percentage and its last valid day.
    """
    if weight_kg <= 0:
        raise CannotShip("no weight")
    for limit, price in TIERS:
        if weight_kg <= limit:
            break
    else:
        raise CannotShip("too heavy")
    if country == HOME:
        if subtotal >= FREE_FROM and weight_kg <= FREE_UP_TO_KG and not express:
            return Decimal("0.00")
    else:
        price += ABROAD_SURCHARGE
    if express:
        price *= EXPRESS_FACTOR
    if coupon is not None:
        percent, last_day = coupon
        if today <= last_day:
            price -= price * percent / 100
    return price.quantize(Decimal("0.01"), ROUND_HALF_UP)


def cheapest(options):
    """Return the name of the cheapest option, the first one when several cost the same."""
    return min(options, key=options.get)


def is_holiday(day: date):
    """Nothing is picked up on weekends and on the first of January."""
    return day.weekday() >= 5 or (day.month, day.day) == (1, 1)
