
class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def display(self):
        print("Brand:", self.brand)
        print("Speed:", self.speed)


class Car(Vehicle):
    def __init__(self, brand, speed, fuel):
        super().__init__(brand, speed)
        self.fuel = fuel

    def display(self):
        print("Car Details")
        super().display()
        print("Fuel Type:", self.fuel)


class Bike(Vehicle):
    def __init__(self, brand, speed, cc):
        super().__init__(brand, speed)
        self.cc = cc

    def display(self):
        print("Bike Details")
        super().display()
        print("Engine CC:", self.cc)


c1 = Car("Tata", 120, "Petrol")
b1 = Bike("Honda", 100, 150)

c1.display()
print("----------------")
b1.display()
