import math
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def set_width(self, width):
        self.width = width

    def set_height(self, height):
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    def get_diagonal(self):
        return math.sqrt(self.width**2 + self.height**2)

    def get_picture(self):
        if self.width > 50 or self.height > 50:
            return "Too big for picture."

        picture = ""
        for get_picture in range(self.height):
            picture += "*" * self.width + "\n"

        return picture

    def get_amount_inside(self, shape):
        return (self.width // shape.width ) * (self.height // shape.height)

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def set_width(self, side):
        self.width = side
        self.height = side

    def set_height(self, side):
        self.width = side
        self.height = side

    def set_side(self, side):
        self.width = side
        self.height = side

    def __str__(self):
        return f"Square(side={self.width})"

    
rect = Rectangle(10, 5)

print(rect)
print("Area:", rect.get_area())
print("Perimeter:", rect.get_perimeter())
print("Diagonal:", rect.get_diagonal())
print("Picture:")
print(rect.get_picture())


square = Square(5)

print(square)
print("Area:", square.get_area())
print("Perimeter:", square.get_perimeter())
print("Diagonal:", square.get_diagonal())
print("Picture:")
print(square.get_picture())


print("Rectangles inside rectangle:", rect.get_amount_inside(Rectangle(2, 2)))
print("Squares inside rectangle:", rect.get_amount_inside(square))