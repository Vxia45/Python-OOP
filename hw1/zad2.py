class Person:
    def __init__(self, name, family, age, nationality):
        self.name = name
        self.family = family
        self.age = age
        self.nationality = nationality

person1 = Person("Ivan", "Hristov", 16, "Bulgarian")

print(person1.name)
print(person1.family)
print(person1.age)
print(person1.nationality)
