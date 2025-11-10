class Shape:
    def perimeter(self):
        pass

class Rectangle(Shape):
    def perimeter(self):
        a = 2
        b = 3
        print(2 * a + 2 * b) 
    
class Triangle(Shape):
    def perimeter(self):
        a = 2
        b = 3
        c = 4
        print(a + b + c)
    
class Circle(Shape):
    def perimeter(self):
        r = 3
        print(2 * 3.14 * r)
    
r = Rectangle()
t = Triangle()
c = Circle()

r.perimeter()
t.perimeter()
c.perimeter()
