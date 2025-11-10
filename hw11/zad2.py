from abc import ABC, abstractmethod

class Appliance(ABC):

    @abstractmethod
    def turn_on():
        pass

class WashingMachine(Appliance):
    def turn_on(self):
        print("The machine is on")

class Oven(ABC):
    def turn_on(self):
        print("The oven is on")


w = WashingMachine()
o = Oven()

w.turn_on()
o.turn_on()