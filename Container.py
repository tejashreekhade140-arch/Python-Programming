
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)


class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display(self):
        print("Department:", self.name)

        for employee in self.employees:
            employee.display()


e1 = Employee("Rahul", 30000)
e2 = Employee("Priya", 40000)
e3 = Employee("Amit", 35000)

d1 = Department("IT")
d2 = Department("HR")

d1.add_employee(e1)
d1.add_employee(e2)
d2.add_employee(e3)

d1.display()
print("---------------")
d2.display()
