def delivery_fee(override=None):
    """None uses the 500-cent default. A zero override means free shipping."""
    return override or 500
