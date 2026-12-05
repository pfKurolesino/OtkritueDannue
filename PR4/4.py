import numpy as np
#проверка 4.2 и 4.3
# 4.2. Квадрат евклидова расстояния
x, y, z = np.array([0.]), np.array([1.]), np.array([2.])
rho = lambda a, b: np.sum((a - b)**2)
print("4.2:", rho(x, z), rho(x, y) + rho(y, z))   # 4.0  2.0 -> 4 <= 2 ложно
print("Q(2x) vs 2Q(x):", np.sum((2*x)**2), 2*np.sum(x**2))  # однородность нарушена

# 4.3. Косинусное расстояние
cos = lambda a, b: 1 - np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
print("cos((1,0),(2,0)) =", cos(np.array([1.,0.]), np.array([2.,0.])))  # 0 при разных векторах

a = np.array([1., 0.]); b = np.array([np.sqrt(3)/2, 0.5]); c = np.array([0.5, np.sqrt(3)/2])
print("d(a,b)+d(b,c) =", cos(a,b) + cos(b,c), " d(a,c) =", cos(a,c))  # ~0.268 vs 0.5