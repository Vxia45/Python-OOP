class Book:
    def __init__(self, title, author, number):
        self.__title = title
        self.__author = author
        self.__number = number

    def show(self):
        return f"Title: {self.__title}, Author: {self.__author}, Number: {self.__number}"

book1 = Book(input("Enter title for book 1: "), input("Enter author for book 1: "), int(input("Enter number for book 1: ")))
book2 = Book(input("\nEnter title for book 2: "), input("Enter author for book 2: "), int(input("Enter number for book 2: ")))

print(book1.show())
print(book2.show())