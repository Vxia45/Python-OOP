class Employee:
    def __init__(self, salary):
        self.salary = salary
    
    def __mul__(self, other):
        print(self.salary * other)


e = Employee(1000)

e * 2
 