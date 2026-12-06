
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount Deposited")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Amount Withdrawn")
        else:
            print("Insufficient Balance")

    def get_balance(self):
        return self.__balance


b1 = BankAccount("Rahul", 5000)
b2 = BankAccount("Priya", 8000)

b1.deposit(2000)
b1.withdraw(1000)

print("Rahul Balance:", b1.get_balance())
print("Priya Balance:", b2.get_balance())
