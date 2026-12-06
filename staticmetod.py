
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @staticmethod
    def calculate_gst(price):
        return price * 0.18

    def display(self):
        print("Product:", self.name)
        print("Price:", self.price)
        print("GST:", Product.calculate_gst(self.price))


p1 = Product("Laptop", 50000)
p2 = Product("Mobile", 20000)

p1.display()
print("---------------")
p2.display()
