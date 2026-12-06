
class Engine:
    def start(self):
        print("Engine Started")

    def stop(self):
        print("Engine Stopped")


class Car:
    def __init__(self, name):
        self.name = name
        self.engine = Engine()

    def start_car(self):
        print(self.name)
        self.engine.start()

    def stop_car(self):
        self.engine.stop()


c1 = Car("Tata Nexon")
c2 = Car("Hyundai Creta")

c1.start_car()
c1.stop_car()

print("---------------")

c2.start_car()
c2.stop_car()
