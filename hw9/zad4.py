class Publications:
    def __init__(self, name="", author="", year=""):
        self.name = name
        self.author = author
        self.year = year

    def input(self):
        self.name = input("Enter name: ")
        self.author = input("Enter author: ")
        self.year = input("Enter year: ")

    def show(self):
        return f"Name: {self.name}, Author: {self.author}, Year: {self.year}"
    
class Book(Publications):
    def __init__(self, name="", author="", year="", number=""):
        super().__init__(name, author, year)
        self.number = number

    def show(self):
        return f"Name: {self.name}, Author: {self.author}, Year: {self.year}, Number: {self.number}"
    
class Magazine(Publications):
    def __init__(self, name="", author="", year="", code=""):
        super().__init__(name, author, year)
        self.code = code

    def show(self): 
        return f"Name: {self.name}, Author: {self.author}, Year: {self.year}, Code: {self.code}"

pub1 = Publications()
pub2 = Publications()

pub1.input()
pub2.input()

book1 = Book(pub1.name, pub1.author, pub1.year, "12345")
magazine1 = Magazine(pub1.name, pub1.author, pub1.year, "A1B2C3")

book2 = Book(pub2.name, pub2.author, pub2.year, "67890")
magazine2 = Magazine(pub2.name, pub2.author, pub2.year, "D4E5F6")

print(pub1.show())
print(book1.show())
print(magazine1.show())

print(pub2.show())
print(book2.show())
print(magazine2.show())