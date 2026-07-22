#hybrid inheritance
from A import A
class B(A):
    def lmn(self,age):
        print(f"B class method: {age}")
    
    def __init__(self):
        print("B class constructor")
        #A.__init__(self)
        super().__init__()