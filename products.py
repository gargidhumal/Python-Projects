#multiple inheritance
class product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show_product(self):
        print(f"Product: {self.name}\n, Price: {self.price}")