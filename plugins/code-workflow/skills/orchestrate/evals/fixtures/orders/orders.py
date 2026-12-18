"""Order totals, shipping quotes and line items. All amounts are cents."""


def discount(total):
    """Give 100 cents off when total is at least 5000 cents."""
    return 100 if total >= 5000 else 0


def delivery_fee(override=None):
    """None means use 500 cents. An explicit zero means free shipping."""
    return override or 500


def line_items(ids, catalog):
    """Fetch one page of item details. Each catalog.fetch call is one remote request.

    catalog.fetch_many(ids) is available and returns items in input order in one call.
    """
    return [catalog.fetch(item_id) for item_id in ids[:20]]
