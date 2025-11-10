class Firma:
    def __init__(self, id_num, fname, lname, exp_firma, salary, age):
        self.id_num = id_num
        self.fname = fname
        self.lname = lname
        self.exp_firma = exp_firma
        self.salary = salary
        self.age = age
    
    def bonus(self):
        if 5 <= self.exp_firma <= 10:
            bonus_salary = self.salary * 0.015
        elif self.exp_firma > 10:
            bonus_salary = self.salary * 0.02
        else:
            bonus_salary = self.salary * 0.005
        return bonus_salary
    
    def display_info(self):
        bonus_salary = self.bonus()
        total_salary = self.salary + bonus_salary
        print(f"Name: {self.fname} {self.lname}")
        print(f"ID number: {self.id_num}")
        print(f"Experience: {self.exp_firma} years")
        print(f"Salary: {self.salary} bgn")
        print(f"Bonus: {bonus_salary} bgn")
        print(f"Total salary(with bonus): {total_salary} bgn")
        print(f"Age: {self.age} years")

employees = []

number_of_employees = int(input("Number of employees: "))

for i in range(number_of_employees):
    print(f"\n Emplyee details {i + 1}:")
    id_num = input("ID number: ")
    fname = input("First Name: ")
    lname = input("Last Name: ")
    exp_firma = int(input("Experience: "))
    salary = float(input("Salary: "))
    age = int(input("Age: "))
    
    employee = Firma(id_num, fname, lname, exp_firma, salary, age)
    employees.append(employee)

print("\n Employee details:")
for employee in employees:
    employee.display_info()
