#method overriding
class meth:
    def add(self,a=0,b=0,c=0):
        return a+b+c
        
obj=meth()
print(obj.add(10,20))
print(obj.add(10,20,30))

#operator overloading
print(10+20)
print("hi"+"hello")
print([1,2]+[3,4])

#method overriding(runtime)
class payment:
    def pay(self):
        pass
    print("payment process started....")#common message for all class

class upi(payment):
    def pay(self):
        return "payment done by UPI"

class gpay(payment):
    def pay(self):
        return "payment done by Gpay"
    
class payment_module:
    def payment_process(self,obj):
        print(obj.pay())
    

p=payment_module()
print("payment")
print("1.UPI \n 2.GPAY \n 3.CARD \n 4.EXIT")
choice=int(input("Enter your choice: "))
match choice:
    case 1:
        obj=upi()
        #print(u.pay())
    case 2:
        obj=gpay()
        #print(g.pay())
    case 3:
        pass
    case 4:
        exit()
    case _:
        print("Invalid")

p.payment_process(obj)

#multiple obj
obj=[upi(),gpay()]
for i in obj:
    print(i.pay())

#duck typing-same method in different classes create one variable and 
#                                              store multiple objects
