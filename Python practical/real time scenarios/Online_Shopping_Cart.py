class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.__price = price

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price < 0:
            raise ValueError("Invalid price")
        self.__price = price

    def display(self):
        print(self.pid, self.name, self.__price)


class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, p):
        self.products.append(p)

    def total(self):
        amount = 0
        for p in self.products:
            amount += p.get_price()
        return amount


class Customer:
    def discount(self, amount):
        return amount * 0.05


class PremiumCustomer(Customer):
    def discount(self, amount):
        return amount * 0.15


try:
    cart = ShoppingCart()

    n = int(input("Enter number of products: "))

    for i in range(n):
        pid = int(input("Product ID: "))
        name = input("Product name: ")
        price = float(input("Price: "))

        p = Product(pid, name, price)
        p.set_price(price)
        cart.add_product(p)

    c = PremiumCustomer()
    total = cart.total()

    print("Total:", total)
    print("Discount:", c.discount(total))
    print("Final Amount:", total - c.discount(total))

except ValueError as e:
    print("Error:", e)