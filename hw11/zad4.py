from abc import ABC, abstractmethod

class DrawingTool(ABC):

    @abstractmethod
    def draw():
        pass

class Pencil(DrawingTool):
    def draw(self):
        print("Draw with pencil")

class Brush(DrawingTool):
    def draw(self):
        print("Draw with a brush")

p = Pencil()
b = Brush()

p.draw()
b.draw()