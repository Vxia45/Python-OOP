class Student:

    def __init__(self, name, group, grade):
        self.name = name
        self.group = group
        self.grade = grade

student1 = Student("Ivan", 1, 5.45)

print(student1.name)
print(student1.group)
print(student1.grade)