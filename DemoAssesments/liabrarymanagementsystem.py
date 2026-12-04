
import time
import threading
from datetime import datetime
from discount import calculate_discount


# Q1: Book Class
class Book:

    def __init__(self, bid, name, price):
        self.bid = bid
        self.name = name
        self.__price = 0
        self.set_price(price)
        self.purchase_date = datetime.now().date()

    # Q2: Display
    def display(self):
        print("Book ID:", self.bid)
        print("Book Name:", self.name)
        print("Price:", self.__price)
        print("Purchase Date:", self.purchase_date)

    # Q3: Getter
    def get_price(self):
        return self.__price

    # Q3: Setter
    def set_price(self, price):
        if price <= 0:
            raise ValueError("Invalid Price")
        self.__price = price

    # Q4: Discount
    def calculate_discount(self):
        return calculate_discount(self.__price)


# Q9: Inheritance
class PremiumBook(Book):

    def calculate_discount(self):
        return self.get_price() * 0.30


# Q5: Container Class
class Library:

    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        for book in self.books:
            book.display()
            print("Discount:", book.calculate_discount())
            print("-------------------")

    # Q10: Report
    def generate_report(self):
        print("Library Report Started")
        time.sleep(2)
        self.display_books()
        print("Library Report Completed")


# Main Program
lib = Library()

n = int(input("Enter number of books: "))

for i in range(n):

    bid = int(input("Enter Book ID: "))
    name = input("Enter Book Name: ")

    while True:
        try:
            price = float(input("Enter Price: "))

            if price <= 0:
                raise ValueError("Price must be positive")

            break

        except ValueError as e:
            print("Error:", e)

    choice = input("Enter N for Normal or P for Premium: ")

    if choice.upper() == "P":
        b = PremiumBook(bid, name, price)
    else:
        b = Book(bid, name, price)

    lib.add_book(b)

    print("\nBook Details:")
    b.display()

    print("Getter Price:", b.get_price())
    print("Discount:", b.calculate_discount())


# Q10: Multithreading
t1 = threading.Thread(target=lib.generate_report)

t1.start()
t1.join()

print("Program Completed")
