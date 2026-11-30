class A:
 def __init__(self, a):
    self.a = a

 def __gt__(self, other):
    return self.a > other.a

ob1 = A(int(input("Enter first object 1 value: ")))
ob2 = A(int(input("Enter first object 2 value: ")))
if ob1 > ob2:
 print("ob1 is greater than ob2")
else:
 print("ob2 is greater than ob1")