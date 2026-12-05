import math
class Vector:
    def __init__(self, x: float, y: float, z: float):
        self.x = x
        self.y = y
        self.z = z

    def show_info(self):
        print(f"Вектор: ({self.x}, {self.y}, {self.z})")

    def add(self, other):
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def sub(self, other):
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def length(self):
        return math.sqrt(self.dot(self))

    def angle(self, other):
        c = self.dot(other) / (self.length() * other.length())
        return math.degrees(math.acos(max(-1, min(1, c))))


v1 = Vector(1, 2, 3)
v2 = Vector(4, 5, 6)
v1.show_info()
v2.show_info()
print()
s = v1.add(v2)
print(f"Сумма: ({s.x}, {s.y}, {s.z})")
r = v1.sub(v2)
print(f"Разность: ({r.x}, {r.y}, {r.z})")
print(f"Скалярное произведение: {v1.dot(v2)}")
print(f"Длина v1: {v1.length()}")
print(f"Угол между v1 и v2: {v1.angle(v2)}")