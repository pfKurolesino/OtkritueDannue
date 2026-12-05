class Account:
    def __init__(self, surname: str, number: int, percent: float, date, summa: float):
        self.surname = surname
        self.number = number
        self.percent = percent
        self.date = date
        self.summa = summa

    def show_info(self):
        print("Фамилия владельца: ", self.surname)
        print("Номер счёта: ", self.number)
        print("Процент: ", self.percent)
        print("Дата открытия счёта: ", self.date)
        print("Сумма: ", self.summa)

    def change_surname(self, new_surname):
        self.surname = new_surname

    def take_some_money(self, money):
        summa = self.summa
        if money > summa:
            print("Так нельзя, у вас на счёту меньше денег")
        elif money < 0:
            print("Вам на деньги пофиксили")
        else:
            self.summa = summa - money
            print("Операция прошла успешно:)")

    def popolnenye(self, money):
        if money < 0:
            print("Это уже снятие!")
        else:
            self.summa = self.summa + money
            print(f"Вы успешно пополнили счёт на {money}")

    def interest(self):
        percent = self.percent
        summa = self.summa
        self.summa = summa * (1 + (percent/100))

    def change(self):
        summa = self.summa
        self.summa = summa/86
        print(f"На вашем счету {summa} долларов.")

Account1 = Account("Абдрахманов", 666, 8, "07.09.2026", 7890987656789)
Account1.show_info()
print()
Account1.change_surname("Баба Яга")
Account1.take_some_money(-666)
Account1.popolnenye(-666)
