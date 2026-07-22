#multiple inheritance
class p1:
    def xyz(self):
        print("from p1 xyz")

    def show(self):
        print("from p1 show")

    def __init__(self,name):
        self.name = name
        print("p1 constructor called")
        print(self.name)
        
