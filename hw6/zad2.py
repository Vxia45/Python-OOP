class Polygon:
    def p_disp(self):
        print("object is a Polygon")

class Rectangle(Polygon):
    def r_disp(self):
        print("object is a Rectangle")

class Square(Rectangle):
    def s_disp(self):
        print("object is a Square")

polygon = Polygon()
rectangle = Rectangle()
square = Square()

print("Methods for Polygon:")
polygon.p_disp()
print()

print("Methods for Rectangle:")
rectangle.p_disp()  
rectangle.r_disp()  
print()

print("Methods for Square:")
square.p_disp() 
square.r_disp()  
square.s_disp()  
