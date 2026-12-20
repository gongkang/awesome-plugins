"""Order totals and shipping quotes. All amounts are cents."""


def discount(total):
    """Give 100 cents off when total is at least 5000 cents."""
    return 100 if total >= 5000 else 0


def delivery_fee(override=None):
    """None means use 500 cents. An explicit zero means free shipping."""
    return 500 if override is None else override
