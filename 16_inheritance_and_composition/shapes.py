# Topic 16 - Inheritance
# Shape is an abstract base class: it says every shape MUST have area()

import math
from abc import ABC, abstractmethod


class Shape(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        pass

    def describe(self):
        print(f"{self.name} with area {self.area():.2f}")


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")     # run Shape's __init__ to set the name
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    # a square IS a rectangle with equal sides
    def __init__(self, side):
        super().__init__(side, side)
        self.name = "Square"

    # area() comes from Rectangle, I don't write it again

    def describe(self):
        # overriding: my own version, but I still use the parent one
        super().describe()
        print(f"  (all sides are {self.width})")


if __name__ == "__main__":
    shapes = [Circle(3), Rectangle(4, 5), Square(4)]

    for shape in shapes:
        shape.describe()        # same call, each class does its own thing

    total = 0
    for shape in shapes:
        total += shape.area()
    print(f"Total area: {total:.2f}")
    print()

    print("Square is a Rectangle?", isinstance(Square(2), Rectangle))
    print("Square is a Shape?", isinstance(Square(2), Shape))

    # can't make a plain Shape, area() is abstract
    try:
        blob = Shape("Blob")
    except TypeError as e:
        print("Error:", e)


    # a class that forgets area() also can't be created
    class Triangle(Shape):
        def __init__(self, base, height):
            super().__init__("Triangle")
            self.base = base
            self.height = height

    try:
        t = Triangle(3, 4)
    except TypeError as e:
        print("Error:", e)
