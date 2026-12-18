class Catalog:
    """SKUs are unique within a shop. Prices are integer cents, including zero."""

    def __init__(self, prices):
        self._prices = prices
        self._cache = {}

    def price(self, shop, sku):
        if sku not in self._cache:
            self._cache[sku] = self._prices.get((shop, sku))
        return self._cache[sku]

    def quote(self, shop, cart):
        total = 0
        for sku, qty in cart:
            price = self.price(shop, sku)
            if price is None:
                raise ValueError(f"Unavailable item: {sku}")
            total += price * qty
        return total
