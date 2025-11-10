class Car:
    wheels = 4

    def __init__(self, car_brand, car_model, car_price, car_color, manufacture_year):
        self.car_brand = car_brand
        self.car_model = car_model
        self.car_price = car_price
        self.car_color = car_color
        self.manufacture_year = manufacture_year

    def display_info(self):
        return (f"Brand: {self.car_brand}, Model: {self.car_model}, Price: {self.car_price}, "
                f"Color: {self.car_color}, Year: {self.manufacture_year}, Wheels: {self.wheels}")

    @classmethod
    def change_wheels(cls, new_wheels):
        cls.wheels = new_wheels


# Създаваме списък от автомобили
car1 = Car("Toyota", "Corolla", 10000, "Red", 2018)
car2 = Car("BMW", "M4", 25000, "Blue", 2020)
car3 = Car("Volkswagen", "Golf4", 5000, "Grey", 2001)
car4 = Car("Mercedes", "AMG", 50000, "Black", 2021)

cars = [car1, car2, car3, car4]


# Функция за сортиране по цена в низходящ ред
def sort_price(cars):
    sorted_cars = sorted(cars, key=lambda car: car.car_price, reverse=True)
    for car in sorted_cars:
        print(car.display_info())


# Функция за извеждане на всички автомобили от дадена марка
def list_by_brand(cars, brand):
    filtered_cars = [car for car in cars if car.car_brand.lower() == brand.lower()]
    for car in filtered_cars:
        print(car.display_info())


# Функция за намиране на най-скъпия автомобил с даден цвят
def search_color(cars, color):
    filtered_cars = [car for car in cars if car.car_color.lower() == color.lower()]
    if not filtered_cars:
        return None
    most_expensive_car = max(filtered_cars, key=lambda car: car.car_price)
    return most_expensive_car


def newest_car(cars):
    newest_cars = max(car for car in cars if car.manufacture_year)
    return newest_cars


# Демонстрация на функционалностите
print("\nСортирани автомобили по цена:")
sort_price(cars)

print("\nАвтомобили от марка 'Toyota':")
list_by_brand(cars, "Toyota")

print("\nНай-скъп автомобил с цвят 'Black':")
most_expensive_black_car = search_color(cars, "Black")
if most_expensive_black_car:
    print(most_expensive_black_car.display_info())
else:
    print("No car found with the specified color.")

print("\nАвтомобили от 2023 г.:")
newest_cars = newest_car(cars)
if newest_cars:
    for car in newest_cars:
        print(car.display_info())
else:
    print("No cars found from 2023.")
