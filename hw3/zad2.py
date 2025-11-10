class Person:
    def __init__(self, name, family, age, nationality):
        self.name = name
        self.family = family
        self.age = age
        self.nationality = nationality

    def print(self):
        print(f"\n Name: {self.name} {self.family}, \n Nationality: {self.nationality}")

person1 = Person("Ivan", "Ivanov", 23, "Bulgarian")
person2 = Person("Gabriela", "Nikolova", 13, "Bulgarian")
person3 = Person("Martin", "Hristov", 42, "Bulgarian")

person1.print()
person2.print()
person3.print()
