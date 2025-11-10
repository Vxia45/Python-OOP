import math

class Numbers:
    def __init__(self, num):
        self.num = num

    def vtora(self):
        return self.num **2
    
    def treta(self):
        return self.num **3
    
    def factoriel(self):
        return math.factorial(self.num)

user_input = int(input("Въведете цяло число: "))
number = Numbers(user_input)


print(number.vtora())
print(number.treta())
print(number.factoriel())

