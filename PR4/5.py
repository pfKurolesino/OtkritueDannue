import numpy as np
import matplotlib.pyplot as plt

axis = np.linspace(-1.3, 1.3, 401)          # создаёт 401 точку от -1.3 до 1.3
U, V = np.meshgrid(axis, axis)              # делает две матрицы координат x1 и x2

values = {
    "L1":   np.abs(U) + np.abs(V),                 # считает норму L1 в каждой точке сетки
    "L2":   np.sqrt(U**2 + V**2),                  # считает норму L2 в каждой точке сетки
    "Linf": np.maximum(np.abs(U), np.abs(V)),      # считает норму L∞ в каждой точке сетки
    "L3":   (np.abs(U)**3 + np.abs(V)**3)**(1/3),  # считает норму Lp при p=3 в каждой точке
}
colors = ["tab:blue", "tab:orange", "tab:green", "tab:red"]  # задаёт цвета для L1, L2, Linf, L3

fig, ax = plt.subplots(figsize=(6, 6))      # создаёт фигуру 6x6 и оси для рисования
for (name, Z), color in zip(values.items(), colors):
    ax.contour(U, V, Z, levels=[1], colors=[color])  # рисует линию уровня Z=1 (границу шара)
    ax.plot([], [], color=color, label=name)         # добавляет пустую линию для легенды
ax.set_aspect("equal")                      # выравнивает масштаб осей (круг не станет эллипсом)
ax.set_xlabel("x1"); ax.set_ylabel("x2")    # подписывает оси
ax.set_title("Границы единичных шаров")     # задаёт заголовок рисунка
ax.legend(); ax.grid(True)                  # включает легенду и сетку
plt.show()                                  # показывает рисунок на экране

axis2 = np.linspace(-1, 5, 601)             # создаёт 601 точку от -1 до 5 (шире, чтобы шар поместился)
U2, V2 = np.meshgrid(axis2, axis2)          # делает две матрицы координат для новой сетки
q1, q2 = 2.0, 1.0                           # задаёт координаты центра q = (2, 1)

distances = {
    "L1":   np.abs(U2 - q1) + np.abs(V2 - q2),                 # считает расстояние L1 до центра q
    "L2":   np.sqrt((U2 - q1)**2 + (V2 - q2)**2),              # считает расстояние L2 до центра q
    "Linf": np.maximum(np.abs(U2 - q1), np.abs(V2 - q2)),      # считает расстояние L∞ до центра q
}

fig, ax = plt.subplots(figsize=(6, 6))      # создаёт вторую фигуру 6x6 и оси
for (name, Z), color in zip(distances.items(), ["tab:blue", "tab:orange", "tab:green"]):
    ax.contour(U2, V2, Z, levels=[2], colors=[color])  # рисует линию уровня Z=2 (границу шара радиуса 2)
    ax.plot([], [], color=color, label=name)           # добавляет пустую линию для легенды
ax.plot(q1, q2, "ko")                       # ставит чёрную точку в центре q
ax.set_aspect("equal")                      # выравнивает масштаб осей
ax.set_xlabel("x1"); ax.set_ylabel("x2")    # подписывает оси
ax.set_title("Шары радиуса 2, центр (2, 1)")# задаёт заголовок рисунка
ax.legend(); ax.grid(True)                  # включает легенду и сетку
plt.show()                                  # показывает рисунок на экране