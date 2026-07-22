#hybrid inheritance
from B import B
from c1 import c1
class D(B, c1):
    def ghi(self,price):
        print(f"D class method: {price}")

    def __init__(self):
        print("D class constructor")
        super().__init__()

obj=D()
obj.abc("Alice")
obj.lmn(25)
obj.pqr(10)
obj.ghi(100)
