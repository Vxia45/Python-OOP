class Number:
    def __init__(self, value):
        self.value = value
    
    def __mul__(self, other):
            return Number(self.value * other.value)
        
a = Number(4)
b = Number(12)
c = a * b
print(c.value)