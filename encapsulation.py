class Account:
    def __init__(self, bal):   # constructor
        self._bal = bal

    def get_bal(self):
        return self._bal

    def set_bal(self, amt):
        self._bal = amt
        print("Balance Updated!")

    def _privatemethod(self):
        return "hello"

    def access_pm(self):
        return self._privatemethod()

    def __Withdraw(self, amt):   # private method
        if amt < self._bal:
            self._bal -= amt
            print("Debited", amt)
        else:
            print("Insufficient Balance")

    def call_Withdraw(self, amt):   # public method
        self.__Withdraw(amt)

    def __deposit(self, amt):   # private method
        if amt>0:
            self._bal += amt
            print("Credited", amt)
       
    def call_deposit(self, amt):   # public method
        self.__deposit(amt)


obj = Account(500)
obj.call_Withdraw(300)
print("Remaining Balance:", obj.get_bal())
obj.call_deposit(200)