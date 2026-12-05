class Kompleksnoe:
    def __init__(self, re1: int, im1: int, re2: int, im2: int):
        self.re1 = re1
        self.im1 = im1
        self.re2 = re2
        self.im2 = im2
    def show_info(self):
        print(f"{self.re1} + {self.im1}i")
        print(f"{self.re2} + {self.im2}i")
        print('если хотите умножить, введите при вызове метода open параметр "y"')
        print('если хотите сложить, введите при вызове метода open параметр "s"')
        print('если хотите вычесть, введите при вызове метода open параметр "v"')
    def oper(self, stroka):
        re1 = self.re1
        re2 = self.re2
        im1 = self.im1
        im2 = self.im2
        if stroka == 's':
            rere = re1 + re2
            imim = im1 + im2
            print(f"{rere} + {imim}i")
        elif stroka == 'v':
            rere = re1 - re2
            imim = im1 - im2
            print(f"{rere} + {imim}i")
        else:
            rere = (re1 * re2 - im1 * im2)
            imim = (re1 * im2 + re2 * im1)
            print(f"{rere} + {imim}i")

s = Kompleksnoe(2, 4, 8, -1)
s.show_info()
print()
s.oper('s')
s.oper('v')
s.oper('y')
