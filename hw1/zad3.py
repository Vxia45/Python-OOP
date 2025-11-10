class Box:
    def  __init__(self, length, width, height):
        self.length = length
        self.width = width
        self.height = height

        
    def volume(self):
        return self.length * self.width * self.height
box1 = Box(8, 5.3, 12)

box_volume = box1.volume()

print(box_volume)
