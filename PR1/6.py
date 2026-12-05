import math


class Circle:
    def __init__(self, x: float, y: float, r: float):
        self.x = x
        self.y = y
        self.r = r

    def show_info(self):
        print(f"Круг: центр ({self.x}, {self.y}), радиус {self.r}")

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def resize(self, k):
        self.r *= k

    def area(self):
        return math.pi * self.r ** 2


class Square:
    def __init__(self, x: float, y: float, side: float):
        self.x = x
        self.y = y
        self.side = side

    def show_info(self):
        print(f"Квадрат: центр ({self.x}, {self.y}), сторона {self.side}")

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def resize(self, k):
        self.side *= k

    def area(self):
        return self.side ** 2


class Rectangle:
    def __init__(self, x: float, y: float, w: float, h: float):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

    def show_info(self):
        print(f"Прямоугольник: центр ({self.x}, {self.y}), стороны {self.w} и {self.h}")

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def resize(self, k):
        self.w *= k
        self.h *= k

    def area(self):
        return self.w * self.h


c = Circle(0, 0, 5)
s = Square(1, 1, 4)
r = Rectangle(2, 2, 3, 6)

c.show_info()
s.show_info()
r.show_info()
print()
c.move(10, 10)
c.resize(2)
print(f"Круг после изменений: центр ({c.x}, {c.y}), радиус {c.r}, площадь {c.area()}")
s.move(5, 5)
s.resize(3)
print(f"Квадрат после изменений: сторона {s.side}, площадь {s.area()}")
r.resize(0.5)
print(f"Прямоугольник после изменений: площадь {r.area()}")