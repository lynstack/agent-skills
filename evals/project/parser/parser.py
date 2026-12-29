def parse(text):
    """Turns "2 x tea @ 3.50" into a count, a name and a price."""
    count, _, rest = text.partition(" x ")
    name, at, price = rest.partition(" @ ")
    if not count.isdigit():
        raise ValueError(f"no count in {text!r}")
    if not at:
        raise ValueError(f"no price in {text!r}")
    return int(count), name.strip(), float(price)
