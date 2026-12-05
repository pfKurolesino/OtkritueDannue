import numpy as np
import matplotlib.pyplot as plt
#Код части А

X = np.array([[2.0,0.0],[1.2,1.2],[0.5,2.5],[3.0,1.0],[2.4,2.4]])
names = np.array(["A","B","C","D","E"])
q = np.array([0.0, 0.0])

d1 = np.sum(np.abs(X - q), axis=1)              # L1
d2 = np.sqrt(np.sum((X - q)**2, axis=1))        # L2
dinf = np.max(np.abs(X - q), axis=1)            # L∞

for i, n in enumerate(names):
    print(f"{n}: L1={d1[i]:.3f}  L2={d2[i]:.3f}  Linf={dinf[i]:.3f}")

for name, d in [("L1", d1), ("L2", d2), ("Linf", dinf)]:
    print(name, "ближайший:", names[np.argmin(d)])
#график

plt.scatter(X[:,0], X[:,1])
for n, (x, y) in zip(names, X):
    plt.annotate(n, (x, y), xytext=(5,5), textcoords="offset points")
plt.scatter(*q, c="red", marker="x", s=100, label="q")
plt.gca().set_aspect("equal"); plt.grid(True); plt.legend()
plt.show()
#код части Б
import numpy as np
import pandas as pd
from metric import Metric

X = np.array([[2.0,0.0],[1.2,1.2],[0.5,2.5],[3.0,1.0],[2.4,2.4]])
names = np.array(["A","B","C","D","E"])

def pairwise_matrix(X, f):
    n = len(X)
    D = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            D[i, j] = f(X[i], X[j])
    return D

for name, f in [("euclidean", Metric.euclidean),
                ("manhattan", Metric.manhattan),
                ("cosine",    Metric.cosine)]:
    D = pairwise_matrix(X, f)
    print(f"\n{name}")
    print(pd.DataFrame(D.round(3), index=names, columns=names))
    print("симметрична:", np.allclose(D, D.T))
    print("диагональ нулевая:", np.allclose(np.diag(D), 0))
    # ближайший сосед, исключая себя
    Dn = D + np.where(np.eye(len(X), dtype=bool), np.inf, 0)
    print("ближайшие соседи:", {names[i]: names[np.argmin(Dn[i])] for i in range(len(X))})