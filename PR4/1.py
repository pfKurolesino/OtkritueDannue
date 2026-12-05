import numpy as np
for name, v in [("a", np.array([3.,-4.])), ("b", np.ones(4)), ("c", np.zeros(4))]:
    print(name,
          np.linalg.norm(v, 1),
          np.linalg.norm(v, 2),
          np.linalg.norm(v, np.inf))
