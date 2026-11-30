class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        subtotal = sum(self.price_map[p] * a for p, a in zip(product, amount))
        if self.customers % self.n == 0:
            subtotal *= (100 - self.discount) / 100
        return float(subtotal)