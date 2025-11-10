class Book:
    def __init__(self, title, genre, price, year):
        self.title = title
        self.genre = genre
        self.price = price
        self.year = year
    
    def discount(self):
        if 2017 <= self.year <= 2021:
            discount = self.price * 0.05
        elif self.year < 2017:
            discount = self.price * 0.1
        else:
            print('no discount')
        return self.price - discount

    def __str__(self):
        return f"{self.title}, {self.genre}, {self.price}, {self.year}"

b1 = Book("1984", "Антиутопия", 25.00, 1949)
b2 = Book("Сборът на часовниковите машини", "Научна фантастика", 18.50, 2020)
b3 = Book("Кратка история на времето", "Популярна наука", 30.00, 1988)
b4 = Book("Убиецът на цветната луна", "Исторически трилър", 28.00, 2017)
b5 = Book("Метро 2033", "Фантастика", 22.00, 2015)
b6 = Book("Произход", "Трилър", 35.00, 2023)

books = [b1, b2, b3, b4, b5, b6]

print("Before deleting: ")
for book in books:
    print(book)

def deleting(books, genre, price):
    list_deleting = [book for book in books if book.genre == genre and book.price == price]
    for book in list_deleting:
        books.remove(book)

deleting(books, "Фантастика", 22.00)
print("\nAfter deleting: ")
for book in books:
    print(book)

def average_pr(books, year):
    filtered_books = [book.price for book in books if book.year > year]
    if filtered_books:
        avg_price = sum(filtered_books) / len(filtered_books)
        return avg_price
    else:
        return 0
avg_price = average_pr(books, 2010)
print(f"\nAvg price: {avg_price}")