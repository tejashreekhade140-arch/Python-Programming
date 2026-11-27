import datetime
import threading
import time
import grade


# Q1: Create Student class

class Student:

    def __init__(self, roll, name):
        self.roll = roll
        self.name = name
        self.__marks = 0
        self.date = datetime.date.today()

    # Q3: Getter method
    def get_marks(self):
        return self.__marks

    # Q3 and Q5: Setter and Exception Handling
    def set_marks(self, marks):

        try:
            marks = int(marks)

            if marks < 0 or marks > 100:
                raise ValueError("Marks must be between 0 and 100")

            self.__marks = marks

        except ValueError as e:
            print("Invalid Marks:", e)

    # Q4: Calculate Grade
    def show_grade(self):
        return grade.calculate_grade(self.__marks)

    # Q2: Display student details
    def display(self):

        print("\n----- Student Details -----")

        print("Roll No:", self.roll)
        print("Name:", self.name)
        print("Marks:", self.get_marks())
        print("Grade:", self.show_grade())
        print("Admission Date:", self.date)


# Q8: Report generation function

    def report(self):

        print("\nReport generating...")

        time.sleep(2)

        print("Report generated successfully!")


# Main program

# Create object
s1 = Student(101, "Tejashree")

# Set marks
s1.set_marks(85)

# Display details
s1.display()

s1.report()
# Q8: Create thread
#t1 = threading.Thread(target=report)


# Start thread
#t1.start()

# Wait for thread
#t1.join()

print("\nProgram completed successfully!")