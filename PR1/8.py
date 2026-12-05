import json
from collections import defaultdict


class Student:
    def __init__(self, id: int, fio: str, birth: str, addr: str, phone: str,
                 fac: str, course: int, grp: str, gpa: float):
        self.id = id
        self.fio = fio
        self.birth = birth
        self.addr = addr
        self.phone = phone
        self.fac = fac
        self.course = course
        self.grp = grp
        self.gpa = gpa

    def show_info(self):
        print(f"ID: {self.id}, ФИО: {self.fio}, Дата рождения: {self.birth}")
        print(f"Адрес: {self.addr}, Телефон: {self.phone}")
        print(f"Факультет: {self.fac}, Курс: {self.course}, Группа: {self.grp}")
        print(f"Средний балл: {self.gpa}, Стипендия: {self.stipend()}")

    def stipend(self):
        if self.gpa >= 4.5:
            return 5000
        elif self.gpa >= 4.0:
            return 3000
        elif self.gpa >= 3.5:
            return 2000
        else:
            return 0

    def to_dict(self):
        return self.__dict__


def save(path, students):
    with open(path, "w", encoding="utf-8") as f:
        json.dump([s.to_dict() for s in students], f, ensure_ascii=False, indent=2)


def load(path):
    with open(path, encoding="utf-8") as f:
        return [Student(**d) for d in json.load(f)]


students = [
    Student(1, "Иванов М.И.", "2005-03-12", "Москва", "111", "ФИТ", 1, "ФИТ-1", 4.7),
    Student(2, "Петров П.Ф.", "2004-07-01", "СПб", "222", "ФИТ", 2, "ФИТ-2", 3.8),
    Student(3, "Сидоров К.С.", "2006-01-20", "Казань", "333", "Эконом", 1, "ЭК-1", 4.2),
]

students[0].show_info()
print()

print("Студенты ФИТ:")
for s in students:
    if s.fac == "ФИТ":
        print(f"  {s.fio}")

print("\nСтуденты по факультетам и курсам:")
d = defaultdict(list)
for s in students:
    d[(s.fac, s.course)].append(s.fio)
for k, v in d.items():
    print(f"  {k}: {v}")

print("\nРодившиеся после 2005:")
for s in students:
    if int(s.birth[:4]) > 2005:
        print(f"  {s.fio} ({s.birth})")

print("\nСтуденты группы ФИТ-1:")
for s in students:
    if s.grp == "ФИТ-1":
        print(f"  {s.fio}")

save("students.json", students)
loaded = load("students.json")
print(f"\nЗагружено из файла: {len(loaded)} студентов")