import numpy as np


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def sigmoid_prime(x):
    s = sigmoid(x)
    return s * (1 - s)

def tanh(x):
    return (np.exp(x)-np.exp(-x))/(np.exp(x) + np.exp(-x))
def tanh_prime(x):
    return 1-tanh(x)^2
def cost(y, a):
    # 避免 log(0) 加小量
    return -np.mean(y * np.log(a + 1e-8) + (1 - y) * np.log(1 - a + 1e-8))


def train(X, Y, epochs, learning_rate):
    m, n = X.shape
    W = np.zeros((n, 1))
    b = 0.0
    Y = Y.reshape(-1, 1)  # 确保 Y 是列向量

    for i in range(epochs):
        Z = np.dot(X, W) + b
        A = sigmoid(Z)

        dZ = A - Y
        dW = np.dot(X.T, dZ) / m
        db = np.sum(dZ) / m

        W -= learning_rate * dW
        b -= learning_rate * db

        J = cost(Y, A)
        if i % 100 == 0:
            print(f"第几{i*100}轮, 损失 = {J}")

    return W, b
def predict(X, Y,W, b):
    Z = np.dot(X, W) + b
    A = sigmoid(Z)
    accurate_rate=np.mean(abs(A-Y))*100
    print("准确值为".format(100-accurate_rate))