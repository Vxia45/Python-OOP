class Circle:
    def __init__(self, radius):
        self.radius = radius

    @staticmethod
    def area(radius):
        return 3.14 * radius ** 2
    
    @classmethod
    def perimeter(cls, radius):
        return 2 * 3.14 * radius
    

print(Circle.area(6))
print(Circle.perimeter(4))
