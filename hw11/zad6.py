class Vhicle:
    def move(self):
        pass

class Car(Vhicle):
    def move(self):
        print("Car is moving")

class Train:
    def move(self):
        print("Train is moving")


class Bicycle:
    def move(self):
        print("Bicycle is moving")


c = Car()
t = Train()
b = Bicycle()

c.move()
t.move()
b.move()