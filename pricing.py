# pricing.py
TAX_RATE = 0.0825


def apply_discount(price: float, percent: float) -> float:
    # used by checkout
    return price - (price * percent / 100)


def total_with_tax(price: float) -> float:
    return round(price + price * TAX_RATE, 2)