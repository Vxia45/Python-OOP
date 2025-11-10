class TriangleChecker:
    def __init__(self, a, b, c ):
        self.a = a
        self.b = b 
        self.c = c
        self.sides = a, b, c
    
    def is_triangle(self):
        try:
            self.sides = [float(side) for side in self.sides]
        except ValueError:
            return "Трябва да въведете само числа!"
        
        if any(side <= 0 for side in self.sides):
            return "Нищо няма да работи с отрицателни числа!"
        
        a, b, c = self.sides
        if a + b > c and a + c > b and b + a > c:
            return "Ура, можете да построите триъгълник!"
        
        else:
            return "Жалко, но не можете да направите триъгълник от това."
        
a = input("a: ")
b = input("b: ")
c = input("c: ")

triangle = TriangleChecker(a, b, c)

print(triangle.is_triangle())