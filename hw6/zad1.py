class Building:
    def __init__(self, height, area, address):
        self.height = height
        self.area = area
        self.address = address

class House(Building):
    def __init__(self, height, area, address, floors, owner):
        super().__init__(height, area, address)
        self.floors = floors
        self.owner = owner

    def show(self):
        print(f"Height: {self.height}m, Area: {self.area}m, Address: {self.address}, Floors: {self.floors}, Owner: {self.owner}")
        print()

    def avg_height(self):
        if self.floors > 0:  
            return self.height / self.floors
        return 0

def most_spacious(houses):
    most_spacious = houses[0]  
    max_avg_height = most_spacious.avg_height()

    for house in houses:  
        avg_height = house.avg_height()
        if avg_height > max_avg_height:
            most_spacious = house
            max_avg_height = avg_height

    return most_spacious

house1 = House(15, 120.5, "ul.Vasil Levski 1", 3, "Ivan Ivanov")
house2 = House(10, 100.0, "bul.Tsar Osvoboditel 25", 2, "Maria Petrova")
house3 = House(20, 200.0, "ul.Rakovski 10", 4, "Georgi Dimitrov")

houses = [house1, house2, house3]

for house in houses:
    house.show()

most_spacious_house = most_spacious(houses)
if most_spacious_house:
    print(f"\nThe most spacious house is:")
    most_spacious_house.show()