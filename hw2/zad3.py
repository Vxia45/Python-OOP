class Phone:
    def __init__(self, brand, model, price, color, manifacture_year):
        self.brand = brand
        self.model = model
        self.price = price
        self.color = color
        self.manifacture_year = manifacture_year
    def discount(self):
        if 2015 <= self.manifacture_year <= 2021:
            disount_price = self.price * 0.05
        elif self.manifacture_year < 2015:
            disount_price = self.price * 0.15
        else:
            disount_price = 0
        return disount_price    
    
    def total_price(self):
        return self.price - self.discount()

    def info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Price: {self.price} bgn")
        print(f"Color: {self.color}")
        print(f"Year: {self.manifacture_year}")
        print(f"Discount: {self.discount()} bgn")
        print(f"Price after discount: {self.total_price()} bgn")
        print("*" * 35)

phone1 = Phone("Samsung", "Galaxy S21", 900.00, "black", 2021)
phone2 = Phone("Apple", "iPhone 16", 1950.00, "white", 2024)
phone3 = Phone("Huawei", "Mate 9 Pro", 200.00, "red", 2016)


print(phone1.info())
print(phone2.info())
print(phone3.info())

