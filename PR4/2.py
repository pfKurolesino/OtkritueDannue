import numpy as np

y_true = np.array([3.0, 5.0, 2.0, 7.0])
y_pred = np.array([2.5, 4.0, 2.5, 8.0])
r = y_true - y_pred          # [0.5, 1.0, -0.5, -1.0]

mae  = np.mean(np.abs(r))          # 0.75
mse  = np.mean(r**2)               # 0.625
rmse = np.sqrt(mse)                # 0.7906

print(r, mae, mse, rmse)
#L1, L2, L(беск)
print(np.linalg.norm(r, 1), np.linalg.norm(r, 2), np.linalg.norm(r, np.inf))

