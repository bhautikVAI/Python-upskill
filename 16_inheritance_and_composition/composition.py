# Topic 16 - Composition
# I wanted shapes with a color.
#
# With inheritance I need a new class for EVERY shape:
#   ColoredCircle(Circle), ColoredRectangle(Rectangle), ColoredSquare(Square) ...
#
# With composition I make ONE class that HAS a shape inside it.

from shapes import Circle, Rectangle, Square


# inheritance way - only works for circles
class ColoredCircle(Circle):
    def __init__(self, radius, color):
        super().__init__(radius)
        self.color = color

    def describe(self):
        print(f"{self.color} {self.name} with area {self.area():.2f}")


# composition way - works for any shape
class ColoredShape:
    def __init__(self, shape, color):
        self.shape = shape      # "has a" shape
        self.color = color

    def area(self):
        return self.shape.area()     # just ask the shape inside

    def describe(self):
        print(f"{self.color} {self.shape.name} with area {self.area():.2f}")


print("Inheritance:")
ColoredCircle(2, "Red").describe()

print()
print("Composition:")
colored = [
    ColoredShape(Circle(2), "Red"),
    ColoredShape(Rectangle(3, 6), "Blue"),
    ColoredShape(Square(5), "Green"),
]
for item in colored:
    item.describe()

# I can even change the shape later, can't do that with inheritance
colored[0].shape = Square(1)
colored[0].describe()

# My rule:
# inheritance -> "is a"  (a Square IS a Rectangle)
# composition -> "has a" (a ColoredShape HAS a shape and a color)
# If I need to mix features (color, border, shadow...) composition is easier.
