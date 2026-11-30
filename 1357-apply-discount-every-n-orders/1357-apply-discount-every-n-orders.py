class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.customerNumber = 0
        self.n, self.discount = n, discount
        self.price = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customerNumber += 1
        bill = sum(self.price[prd] * amt for prd, amt in zip(product, amount))

        if self.customerNumber % self.n == 0:
            bill = bill * (100 - self.discount) / 100
        
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)