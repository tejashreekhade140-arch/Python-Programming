
class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid Salary")

    def calculate_bonus(self):
        return self.__salary * 0.10

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.get_salary())
        print("Bonus:", self.calculate_bonus())


e1 = Employee(101, "Rahul", 30000)
e2 = Employee(102, "Priya", 40000)

e1.display()
print("----------------")

e2.set_salary(45000)
e2.display()
