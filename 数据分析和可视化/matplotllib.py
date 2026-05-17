import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 设置中文字体（避免中文乱码）
plt.rcParams['font.sans-serif'] = ['SimHei']   # Windows 黑体
plt.rcParams['axes.unicode_minus'] = False    # 正常显示负号

# 1. 创建画布和3D坐标轴
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# 2. 生成数据
x = np.linspace(0, 5, 100)    # 注意：原题范围是[-5,5]，你用了[0,5]
y = np.linspace(0, 5, 100)
X, Y = np.meshgrid(x, y)
R = np.sqrt(X**2 + Y**2)      # 用 **2 代替 ^
Z = np.sin(R) / (R + 0.1)

# 3. 绘制曲面
surf = ax.plot_surface(X, Y, Z, cmap='viridis', edgecolor='none')

# 4. 添加颜色条
fig.colorbar(surf, ax=ax, shrink=0.6)

# 5. 设置标签和标题
ax.set_xlabel('X 轴')
ax.set_ylabel('Y 轴')
ax.set_zlabel('Z 轴')
ax.set_title('三维曲面图：z = sin(r) / (r + 0.1)')

# 6. 调整视角
ax.view_init(elev=30, azim=60)

# 7. 保存图片（可选）
plt.savefig('surface_plot.png', dpi=300, bbox_inches='tight')

# 8. 显示图形
plt.show()