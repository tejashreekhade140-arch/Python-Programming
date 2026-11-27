
class Bank:

    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient Balance")


b1 = Bank(5000)

b1.deposit(1000)
b1.withdraw(2000)

print("Balance:", b1.get_balance())
