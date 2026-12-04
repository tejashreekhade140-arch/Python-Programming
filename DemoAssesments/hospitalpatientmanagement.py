
import time
import threading
from datetime import datetime
from fees import calculate_fees


# Q1: Patient Class
class Patient:

    def __init__(self, pid, name, age):
        self.pid = pid
        self.name = name
        self.__age = 0
        self.set_age(age)
        self.date = datetime.now().date()

    # Q2: Display
    def display(self):
        print("Patient ID:", self.pid)
        print("Name:", self.name)
        print("Age:", self.__age)
        print("Date:", self.date)

    # Q3: Getter
    def get_age(self):
        return self.__age

    # Q3: Setter
    def set_age(self, age):
        if age <= 0 or age > 120:
            raise ValueError("Invalid Age")
        self.__age = age

    # Q4: Calculate Fees
    def calculate_fees(self):
        return calculate_fees(self.__age)


# Q9: Inheritance
class SeniorPatient(Patient):

    def calculate_fees(self):
        return 200


# Q5: Hospital Container Class
class Hospital:

    def __init__(self):
        self.patients = []

    def add_patient(self, patient):
        self.patients.append(patient)

    def display_patients(self):
        for p in self.patients:
            p.display()
            print("Fees:", p.calculate_fees())
            print("------------------")

    # Q10: Report
    def generate_report(self):
        print("Patient Report Started")
        time.sleep(2)
        self.display_patients()
        print("Patient Report Completed")


# Main Program
h = Hospital()

n = int(input("Enter number of patients: "))

for i in range(n):

    pid = int(input("Enter Patient ID: "))
    name = input("Enter Patient Name: ")

    while True:
        try:
            age = int(input("Enter Age: "))

            if age <= 0 or age > 120:
                raise ValueError("Age must be between 1 and 120")

            break

        except ValueError as e:
            print("Error:", e)

    choice = input("Enter S for Normal or Y for Senior Patient: ")

    if choice.upper() == "Y":
        p = SeniorPatient(pid, name, age)
    else:
        p = Patient(pid, name, age)

    h.add_patient(p)

    p.display()
    print("Getter Age:", p.get_age())
    print("Consultation Fees:", p.calculate_fees())


# Q10: Threading
t1 = threading.Thread(target=h.generate_report)

t1.start()
t1.join()

print("Program Completed")
