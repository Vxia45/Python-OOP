class Calculator:
    def __init__(self, a ,b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b
    
    def subtract(self):
        return self.a - self.b
    
    def multiply(self):
        return self.a * self.b
    
    def divide(self):
        if self.b == 0:
            return "Can't divide by 0"
        else:
            return self.a / self.b
        
    @staticmethod
    def power(a, b):
        return a ** b
    
    @classmethod
    def root(cls, a, b):
        return a ** (1/b)
    
calc = Calculator(9, 2)

print(calc.add())
print(calc.subtract())
print(calc.multiply())
print(calc.divide())
print(Calculator.power(4, 2))
print(Calculator.root(4, 2))


        