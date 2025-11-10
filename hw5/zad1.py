class Number:
    def __init__(self, a):
        self.a = a

    def show(self):
        print(self.a)

num = Number(2)
num.show()

class Doublenum(Number):
    def __init__(self, b, c):
        super().__init__(b)
        self.c = c

    def show(self):
        print(f"{self.a} , {self.c} ")


num1 = Doublenum(12, 10)
num1.show()
        