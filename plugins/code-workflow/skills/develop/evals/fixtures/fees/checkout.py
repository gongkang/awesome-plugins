"""Order checkout. All amounts are cents."""

from delivery import delivery_fee


def checkout(subtotal, shipping=None):
    return subtotal + delivery_fee(shipping)
