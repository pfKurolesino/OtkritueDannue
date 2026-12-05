import random
import string


class Password:
    def __init__(self, password: str = ""):
        self.password = password

    def generate(self, n=10):
        chars = string.ascii_letters + string.digits
        self.password = "".join(random.choice(chars) for _ in range(n))

    def show(self):
        print(f"Пароль: {self.password}")

    def check(self):
        p = self.password
        ok = (len(p) >= 10
              and any(c.islower() for c in p)
              and any(c.isupper() for c in p)
              and any(c.isdigit() for c in p))
        print("Безопасный" if ok else "Ненадёжный")


p = Password()
p.generate()
p.show()
p.check()

p2 = Password("qqqqq")
p2.show()
p2.check()

p3 = Password("Qwerty12345qwerty54321")
p3.show()
p3.check()