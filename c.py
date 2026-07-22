#multiple inheritance
from p1 import p1
from p2 import p2
class c(p1,p2):
    def pqr(self):
        print("from c")

    def call_p2_show(self):
        return p2.show(self) #for same method in both classes, we can call the method of specific class using class name and passing self as argument

    def __init__(self,name,age):
        print("c constructor called")
        p1.__init__(self,name) #calling constructor of p1
        p2.__init__(self,age) #calling constructor of p2


obj=c("Alice", 25)
#obj.xyz()
#obj.abc()
#obj.pqr()
#obj.show()


