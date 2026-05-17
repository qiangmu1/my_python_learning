import numpy as np
import pandas as pd
from pr import pr


def load_planar_dataset():
    np.random.seed(1)
    m = 400
    N = int(m / 2)
    D = 2
    X = np.zeros((m, D))
    Y = np.zeros((m, 1), dtype='uint8')
    a = 4

    for j in range(2):
        ix = range(N * j, N * (j + 1))
        t = np.linspace(j * 3.12, (j + 1) * 3.12, N) + np.random.randn(N) * 0.2
        r = a * np.sin(4 * t) + np.random.randn(N) * 0.2
        X[ix] = np.c_[r * np.sin(t), r * np.cos(t)]
        Y[ix] = j

    # X = X.T
    # Y = Y.T

    return X, Y
# 你的浅层神经网络训练函数（仅修正错误）
def double_floor(X, Y, epochs, learning_rate, s):
    m, n = X.shape
    np.random.seed(1)  # 可复现
    W_1 = np.random.randn(n, s)    # 小随机数
    b_1 = np.zeros((1, s))  # 偏置仍可零
    W_2 = np.random.randn(s, 1)
    b_2 = 0.0

    for i in range(epochs):
        # 正向传播：修正未定义变量b → b1/b2
        Z_1 = np.dot(X, W_1) + b_1
        A_1 = np.tanh(Z_1)
        Z_2 = np.dot(A_1, W_2) + b_2
        A_2 = 1 / (1 + np.exp(-Z_2))  # 直接写sigmoid，不额外定义

        # 修正：损失函数变量A → A_2
        J = -np.mean(Y * np.log(A_2 + 1e-8) + (1 - Y) * np.log(1 - A_2 + 1e-8))

        # 反向传播：全量修正公式/变量/维度
        D_Z_2 = A_2 - Y
        # 修正：分母s→m，转置简化
        D_W_2 = np.dot(A_1.T, D_Z_2) / m
        D_b_2 = np.sum(D_Z_2, axis=0) / m
        # 修正：错误变量W_Z_2、^平方、乘法格式
        D_Z_1 = np.dot(D_Z_2, W_2.T) * (1 - A_1 ** 2)
        D_W_1 = np.dot(X.T, D_Z_1) / m
        D_b_1 = np.sum(D_Z_1, axis=0) / m

        # 最核心修正：更新权重W/b，不是更新Z
        W_1 -= learning_rate * D_W_1
        W_2 -= learning_rate * D_W_2
        b_1 -= learning_rate * D_b_1
        b_2 -= learning_rate * D_b_2

        # 修正打印语法
        if i % 100 == 0:
            print(f"已经经过{i}轮")
            print(f"现在J={J}")

    # 返回权重，给预测函数用
    return W_1, W_2, b_1, b_2


# 你的预测函数（仅修正错误，保留pr/Series）
def predict(X, Y, W_1, W_2, b_1, b_2):
    Z_1 = np.dot(X, W_1) + b_1
    A_1 = np.tanh(Z_1)
    Z_2 = np.dot(A_1, W_2) + b_2
    A_2 = 1 / (1 + np.exp(-Z_2))

    # 修正字典语法，保留你要的格式
    d = {
        '实际值': pd.Series(Y.flatten()),
        '理论值': pd.Series(A_2.flatten()),
        '误差': pd.Series(abs(A_2 - Y).flatten())
    }
    pr("预测结果如下")
    pr(pd.DataFrame(d))
    pr("我们的准确率为")
    # 补齐：准确率计算
    mae = np.mean(np.abs(Y - A_2))
    score = 1 - mae
    print(f"MAE = {mae:.4f}, 概率精确度 = {score:.4f}")

# ------------------- 测试调用 -------------------
if __name__ == "__main__":
    # 随机测试数据
    X,Y=load_planar_dataset()
    # 训练
    w1, w2, b1, b2 = double_floor(X, Y, epochs=100000, learning_rate=0.8, s=4)
    # 预测

    predict(X, Y, w1, w2, b1, b2)
