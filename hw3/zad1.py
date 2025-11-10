class Arithmetics:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    def prints(self):
        print(f"a = {self.a}, b = {self.b}")
 
    def sum(self):
        return self.a + self.b
    
    def diff(self):
        return self.a - self.b
    
    def multiplied(self):
        return self.a * self.b

    def division(self):
        if self.a == 0 or self.b == 0:
            print("Zero division")
        else:
            return self.a / self.b

a = float(input("a: "))
b = float(input("b: "))

arithmetic = Arithmetics(a, b)

arithmetic.prints()

print(f"Sum: {arithmetic.sum()}, \nDifference: {arithmetic.diff()}, \nMultiplied: {arithmetic.multiplied()}, \nDivision: {arithmetic.division()}")