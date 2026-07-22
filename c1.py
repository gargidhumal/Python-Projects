#hybrid inheritance
from A import A
class c1(A):
    def pqr(self,qty):
        print(f"C1 class method: {qty}")

    def __init__(self):
        print("C1 class constructor")
        #A.__init__(self)
        super().__init__()