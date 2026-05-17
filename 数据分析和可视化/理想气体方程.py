import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['axes.grid'] = True
plt.rcParams['grid.alpha'] = 0.3

V = np.array([220, 215, 210, 205, 200, 195, 190, 185, 180, 175])
delta_P = np.array([4.27, 6.55, 9.18, 11.67, 14.50, 17.29, 20.31, 23.36, 26.78, 30.33])
P_atm = 96.34
P = P_atm + delta_P

inv_P = 1 / P
k, b, r, p, std = stats.linregress(inv_P, V)

plt.scatter(inv_P, V, marker='o', s=50)
x_line = np.linspace(min(inv_P), max(inv_P), 100)
y_line = k * x_line + b
plt.plot(x_line, y_line, 'r-', label=f'拟合: V = {k:.2f}·(1/P) + {b:.2f}')
plt.xlabel('1/P (1/kPa)')
plt.ylabel('V (mL)')
plt.title('玻意耳定律')
plt.legend()
plt.show()

print(f"斜率 = {k:.6f}")
print(f"截距 = {b:.6f}")
print(f"R² = {r ** 2:.6f}")

# 查理定律数据
t = np.array([21.6, 24.6, 27.6, 30.6, 33.6, 36.6, 39.6, 42.6, 45.6, 48.6])
delta_P = np.array([4.66, 8.98, 10.93, 12.48, 13.74, 14.97, 16.08, 17.16, 18.23, 19.28])
P_atm = 96.34
P = P_atm + delta_P
T = t + 273.15

# 线性拟合：P = k * T + b
k, b, r, p, std = stats.linregress(T, P)

plt.scatter(T, P, marker='o', s=50)
x_line = np.linspace(min(T), max(T), 100)
y_line = k * x_line + b
plt.plot(x_line, y_line, 'r-', label=f'拟合: P = {k:.4f}·T + {b:.2f}')
plt.xlabel('T (K)')
plt.ylabel('P (kPa)')
plt.title('查理定律')
plt.legend()
plt.show()

print(f"斜率 k = {k:.6f} kPa/K")
print(f"截距 b = {b:.4f} kPa")
print(f"R² = {r**2:.6f}")

# 外推绝对零度
T0 = -b / k
print(f"外推绝对零度 T0 = {T0:.2f} K = {T0 - 273.15:.2f} °C")