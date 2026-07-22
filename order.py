#multiple inheritance
from payment import payment
from products import product

class order(product,payment):
    def bill(self):
        qty=int(input("Enter the quantity: "))
        total=self.price*qty
        print(self.show_product())
        print(self.pay(total))
        
obj=order("Laptop",5000)
obj.bill()
