
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks")

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.__marks)


s1 = Student("Rahul", 75)
s2 = Student("Priya", 85)

s1.set_marks(90)
s2.set_marks(95)

s1.display()
s2.display()
