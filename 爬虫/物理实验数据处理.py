import numpy as np
import matplotlib.pyplot as plt
import warnings

# 可选：忽略 matplotlib 字体警告（如果需要更干净的输出）
warnings.filterwarnings('ignore', category=UserWarning, module='matplotlib')

# ==================== 配置 matplotlib 中文字体 ====================
plt.rcParams['font.sans-serif'] = ['SimHei']        # 使用黑体显示中文
plt.rcParams['axes.unicode_minus'] = False          # 正常显示负号
plt.rcParams['font.family'] = 'sans-serif'          # 统一字体族

# ==================== 原始数据 ====================
# 直径 (mm)
diameters = np.array([5.58, 6.09, 6.58, 7.01, 7.43, 7.82, 8.18, 8.55, 8.89, 9.21])
r = diameters / 2                     # 半径 (mm)
r_sq = r ** 2                         # r_n^2 (mm²)

# 级次
n = np.arange(7, 17)                  # 7,8,...,16
x = n - 1                             # 公式中的 (n-1)

# ==================== 过原点拟合: r_sq = k * x ====================
k = np.sum(r_sq * x) / np.sum(x ** 2)   # 斜率 = Rλ
r_sq_fit = k * x                        # 拟合值

# 相关系数 (评价线性关系)
corr = np.corrcoef(r_sq, r_sq_fit)[0, 1]

# ==================== 波长与曲率半径 ====================
lambda_nm = 587.6                         # nm
lambda_mm = lambda_nm / 1_000_000         # 转换为 mm (5.876e-4 mm)
R_mm = k / lambda_mm                      # 曲率半径 (mm)
R_m = R_mm / 1000                         # 曲率半径 (m)

# 输出结果
print("========== 拟合结果 ==========")
print(f"过原点拟合斜率 k = {k:.6f} mm²")
print(f"相关系数 r = {corr:.6f}")
print(f"R² = {corr**2:.6f}")
print(f"波长 λ = {lambda_nm} nm = {lambda_mm:.6e} mm")
print(f"曲率半径 R = {R_mm:.2f} mm = {R_m:.2f} m")

# ==================== 绘图 ====================
plt.figure(figsize=(8, 5))
plt.scatter(x, r_sq, color='blue', s=50, label='实验数据 (半径)')
plt.plot(x, r_sq_fit, 'r-', linewidth=2, label=f'过原点拟合: $r^2 = {k:.4f} \\cdot (n-1)$')

# 标签（使用 LaTeX 数学模式避免上标警告）
plt.xlabel(r'$(n-1)$', fontsize=12)
plt.ylabel(r'$r_n^2\ (\mathrm{mm}^2)$', fontsize=12)
plt.title(r'透射式牛顿环亮环 $r_n^2 = (n-1) R \lambda$ 关系图', fontsize=14)

plt.legend(fontsize=10)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()