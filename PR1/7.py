class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def show_info(self):
        print(f"Товар: {self.name}, цена {self.price}")

    def cost(self):
        return self.price


class WeightProduct(Product):
    def __init__(self, name: str, price: float, weight: float):
        super().__init__(name, price)
        self.weight = weight

    def show_info(self):
        print(f"Товар на вес: {self.name}, цена за кг {self.price}, вес {self.weight}")

    def cost(self):
        return self.price * self.weight


class PieceProduct(Product):
    def __init__(self, name: str, price: float, qty: int):
        super().__init__(name, price)
        self.qty = qty

    def show_info(self):
        print(f"Штучный товар: {self.name}, цена {self.price}, количество {self.qty}")

    def cost(self):
        return self.price * self.qty


class Group:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def total(self):
        return sum(i.cost() for i in self.items)

    def show_info(self):
        for i in self.items:
            i.show_info()
        print(f"Общая стоимость группы: {self.total()}")


g = Group()
g.add(WeightProduct("Яблоки", 100, 2.5))
g.add(PieceProduct("Хлеб", 40, 3))
g.add(WeightProduct("Сыр", 800, 0.3))
g.show_info()