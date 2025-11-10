class Figure:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Circle(Figure):
    def __init__(self, radius):
        super().__init__(radius, radius)
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius
    
class Triangle(Figure):
    def __init__(self, a, b, c):
        super().__init__(a, b)
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5

    def perimeter(self):
        return self.a + self.b + self.c
    

class Rectangle(Figure):
    def __init__(self, a, b):
        super().__init__(a, b)
        self.a = a
        self.b = b

    def area(self):
        return self.a * self.b

    def perimeter(self):
        return 2 * (self.a + self.b)

print(Circle(6).area())
print(Circle(4).perimeter())
print(Triangle(2, 6, 5).area())
print(Triangle(2, 6, 5).perimeter())
print(Rectangle(3, 4).area())
print(Rectangle(5, 8).perimeter())

    