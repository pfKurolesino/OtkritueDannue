import math
class KvadratnoeYravnenie:
    
    def __init__(self, aa: int, bb: int, cc: int):
        self.aa = aa
        self.bb = bb
        self.cc = cc
    def Show_info(self):
        print(f'Параметр a: {self.aa}')
        print(f'Параметр b: {self.bb}')
        print(f'Параметр c: {self.cc}')
    def reshenie(self):
        
        aa = self.aa
        bb = self.bb
        cc = self.cc
        if aa == 0 and bb == 0 and cc != 0:
            print('Решений нет')
        elif aa == 0 and bb == 0 and cc == 0:
            print('Решений бесконечно много')
        elif aa == 0:
            r = - cc / bb
            print(f'Ответ: {r}')
        else:
            d = bb * bb - (4 * aa * cc)
            if d > 0:
                dd = math.sqrt(d)
                r1 = (- bb - dd) / (2 * aa)
                r2 = (- bb + dd) / (2 * aa)
                print(f'Ответ: {r1} и {r2}')
            elif d == 0:
                r = - bb / (2 * aa)
                print(f'Ответ: {r}')
            else:
                print('Решений нет')

s = KvadratnoeYravnenie(6, -3, -222)
s.Show_info()
print()
s.reshenie()

