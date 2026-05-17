import numpy as np
def sigmoid(z):
    return 1 / (1 + np.exp(-z))
# 数据
X = np.array([[2, 8],
              [3, 7],
              [5, 6],
              [7, 5],
              [9, 4]])
y = np.array([0, 0, 1, 1, 1])

m = X.shape[0]  # 样本数 5
n = X.shape[1]  # 特征数 2

# 初始化参数（列向量形式方便计算）
W = np.zeros((n, 1))  # 2x1 列向量
b = 0.0

alpha = 0.1  # 学习率
epochs = 1000  # 迭代次数

for epoch in range(epochs):
    # 前向传播
    Z = X.dot(W) + b  # 形状 (5,1)
    A = sigmoid(Z)  # (5,1)

    # 计算损失（交叉熵）
    J = -np.mean(y * np.log(A + 1e-8) + (1 - y) * np.log(1 - A + 1e-8))

    # 反向传播（梯度）
    dZ = A - y.reshape(-1, 1)  # (5,1)
    dW = (1 / m) * X.T.dot(dZ)  # (2,1)
    db = (1 / m) * np.sum(dZ)

    # 更新参数
    W -= alpha * dW
    b -= alpha * db

    if epoch % 100 == 0:
        print(f"Epoch {epoch}, Loss = {J:.6f}")

print(f"\n训练完成！")
print(f"W = {W.ravel()}")
print(f"b = {b:.4f}")

# 预测新样本（例如学习6小时、睡眠5小时）
x_new = np.array([[6, 5]])
prob = sigmoid(x_new.dot(W) + b)
print(f"\n新样本 (6,5) 通过概率 = {prob[0, 0]:.4f}")