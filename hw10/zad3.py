class Shapes:
    def area(self):
        pass

class Usporednik(Shapes):
    def __init__(self, a, h):
        self.a = a
        self.h = h
    def area(self):
        return self.a * self.h
        
class Trapec(Shapes):
    def __init__(self, a, b, h):
        self.a = a
        self.b = b
        self.h = h
    def area(self):
        return (self.a + self.b) * self.h / 2
    
shapes = [Usporednik(2, 7), Trapec(4, 3, 5)]

for shape in shapes:
    print(shape.area())