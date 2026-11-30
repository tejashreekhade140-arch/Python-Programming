class A:
 def __init__(self, a):
    self.a = a

 def __lt__(self, other):
    return "ob1 is less than ob2" if self.a < other.a else "ob2 is les"

 def __eq__(self, other):
     return "Both are equal" if self.a == other.a else "Not equal"
#ob1 = A(2)
#ob2 = A(3)
ob1 = A(int(input("Enter first object 1 value: ")))
ob2 = A(int(input("Enter first object 2 value: ")))
print(ob1 < ob2)
print("Enter values for comparison")
ob3 = A(int(input("Enter first object 3 value: ")))
ob4 = A(int(input("Enter first object 4 value: ")))
print(ob3 == ob4)

# Delegate Demo
class Engine:
    def start(self):
        print("Engine Started")
class Car:
    def __init__(self):
        self.engine = Engine()
    def drive(self):
        self.engine.start()
        print("Car Moving")
c = Car()
c.drive()

#Static method example 2
class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(c):
        return (c * 9/5) + 32
print(Temperature.celsius_to_fahrenheit(30))

# container
class Student:
    def __init__(self,name):
        self.name = name
class Department:
    def __init__(self):
        self.students = []
    def add_student(self,s):
        self.students.append(s)
    def show(self):
        for s in self.students:
            print(s.name)
d = Department()
d.add_student(Student("Amit"))
d.add_student(Student("Riya"))
d.show()