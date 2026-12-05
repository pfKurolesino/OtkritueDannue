import numpy as np

class Metric:

    @staticmethod
    def _vector(x):  # проверка одного вектора
        """Проверка: непустой одномерный массив конечных чисел."""
        x = np.asarray(x, dtype=float)
        if x.ndim != 1 or x.size == 0:
            raise ValueError("Ожидается непустой одномерный массив")
        if not np.all(np.isfinite(x)):
            raise ValueError("Координаты должны быть конечными")
        return x

    @staticmethod
    def _pair(x, y):  # проверка пары векторов
        """Проверка пары векторов: оба валидны и одинаковой длины."""
        x = Metric._vector(x)
        y = Metric._vector(y)
        if x.shape != y.shape:
            raise ValueError("Размерности векторов должны совпадать")
        return x, y

    @staticmethod
    def norm_l1(x):  # норма L1
        """Норма L1: сумма модулей координат."""
        x = Metric._vector(x)
        return float(np.sum(np.abs(x)))

    @staticmethod
    def norm_l2(x):  # норма L2
        """Норма L2: евклидова длина вектора."""
        x = Metric._vector(x)
        return float(np.sqrt(np.sum(x**2)))

    @staticmethod
    def norm_linf(x):  # норма L∞
        """Норма L∞: максимальный модуль координаты."""
        x = Metric._vector(x)
        return float(np.max(np.abs(x)))

    @staticmethod
    def euclidean(x, y):  # евклидово расстояние
        """Евклидово расстояние: L2 от разности векторов."""
        x, y = Metric._pair(x, y)
        return float(np.sqrt(np.sum((x - y)**2)))

    @staticmethod
    def manhattan(x, y):  # манхеттенское расстояние
        """Манхеттенское расстояние: L1 от разности."""
        x, y = Metric._pair(x, y)
        return float(np.sum(np.abs(x - y)))

    @staticmethod
    def chebyshev(x, y):  # расстояние Чебышёва
        """Расстояние Чебышёва: L∞ от разности."""
        x, y = Metric._pair(x, y)
        return float(np.max(np.abs(x - y)))

    @staticmethod
    def minkowski(x, y, p=3):  # расстояние Минковского
        """Расстояние Минковского; допускается только p >= 1."""
        x, y = Metric._pair(x, y)
        if not np.isfinite(p) or p < 1:
            raise ValueError("p должно быть конечным и >= 1")
        return float(np.sum(np.abs(x - y)**p)**(1.0/p))

    @staticmethod
    def cosine(x, y):  # косинусное расстояние
        """Косинусное расстояние: 1 - косинус угла; нулевые векторы запрещены."""
        x, y = Metric._pair(x, y)
        nx = np.sqrt(np.sum(x**2))
        ny = np.sqrt(np.sum(y**2))
        if nx == 0 or ny == 0:
            raise ValueError("Нулевые векторы недопустимы")
        similarity = np.sum(x * y) / (nx * ny)
        similarity = np.clip(similarity, -1.0, 1.0)  # компенсация округления
        return float(1.0 - similarity)


from scipy.spatial import distance

x = np.array([1.0, 2.0, 3.0])
y = np.array([4.0, 6.0, 3.0])

# Пары: (имя, наша реализация, эталон SciPy)
pairs = [
    ("euclidean", Metric.euclidean(x, y), distance.euclidean(x, y)),
    ("manhattan", Metric.manhattan(x, y), distance.cityblock(x, y)),
    ("chebyshev", Metric.chebyshev(x, y), distance.chebyshev(x, y)),
    ("minkowski p=3", Metric.minkowski(x, y, 3), distance.minkowski(x, y, 3)),
    ("cosine", Metric.cosine(x, y), distance.cosine(x, y)),
]

# Сверка со SciPy: выводим оба значения и флаг совпадения
for name, mine, ref in pairs:
    ok = np.isclose(mine, ref, rtol=1e-9, atol=1e-12)
    print(f"{name:15} Metric={mine:.12f}  SciPy={ref:.12f}  совпадает={ok}")

# Страховка: если хоть одно расхождение — AssertionError
assert all(np.isclose(m, r, rtol=1e-9, atol=1e-12) for _, m, r in pairs)
print("Все проверки со SciPy пройдены")