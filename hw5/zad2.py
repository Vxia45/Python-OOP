class Student:
    def __init__(self, name, age , school_name):
        self.name = name
        self.age = age
        self.school_name = school_name

    def show(self):
        print(f"Name: {self.name},\nAge: {self.age},\nSchool name: {self.school_name}")
        

class Group(Student):
    def __init__(self, name, age , school_name, group_num, student_num):
        super().__init__(name, age, school_name)
        self.group_num = group_num
        self.student_num = student_num

    def show(self):
        print(f"Name: {self.name},\nAge: {self.age},\nSchool name: {self.school_name}, \nGroup number: {self.group_num},\nStudent number: {self.student_num}")

student_nums = int(input("How many students you wanna enter: "))
students = []

for i in range(student_nums):
    name = input(f"\nName {i+1}: ")
    age = int(input(f"Age {i+1}: "))
    school_name = input(f"School name{i+1}: ")
    group_num = int(input(f"Group number {i+1}: "))
    student_num = int(input(f"Student number {i+1}: "))
    
    student = Group(name, age, school_name, group_num , student_num)
    students.append(student)


for stundent in students:
    print(f"Name: {student.name}, Age: {student.age}")


group = int(input("\nWhich group u want info for: "))

print(f"\nInfo for the student in group {group}:")
for student in students:
    if student.group_num == group:
        student.show()

