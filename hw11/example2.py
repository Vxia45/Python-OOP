from abc import ABC, abstractmethod

class MyABC(ABC):
    @abstractmethod
    def do_something(self):
        pass

class SomeClass:
    def do_something(self):
        print("Doing something!")

MyABC.register(SomeClass)

obj = SomeClass()
print(isinstance(obj, MyABC)) # True
