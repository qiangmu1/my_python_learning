import tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np

# 1. 加载 MNIST 数据集
(train_images, train_labels), (test_images, test_labels) = tf.keras.datasets.mnist.load_data()

# 2. 预处理：归一化 + 增加通道维度（灰度图通道=1）
train_images = train_images.astype('float32') / 255.0
test_images  = test_images.astype('float32') / 255.0
train_images = train_images.reshape(-1, 28, 28, 1)   # (60000, 28, 28, 1)
test_images  = test_images.reshape(-1, 28, 28, 1)    # (10000, 28, 28, 1)

# 3. 构建卷积神经网络模型
model = models.Sequential([
    # 第一层卷积: 32个3x3滤波器, ReLU激活, 输入28x28x1
    layers.Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)),
    # 池化层: 2x2窗口, 步长2, 输出13x13x32
    layers.MaxPooling2D((2,2)),
    # 第二层卷积: 64个3x3滤波器, 输出11x11x64
    layers.Conv2D(64, (3,3), activation='relu'),
    # 池化层: 输出5x5x64
    layers.MaxPooling2D((2,2)),
    # 展平: 将5x5x64拉直为1600维向量
    layers.Flatten(),
    # 全连接层: 128个神经元, ReLU
    layers.Dense(128, activation='relu'),
    # 输出层: 10个神经元, softmax输出概率
    layers.Dense(10, activation='softmax')
])

# 4. 编译模型
model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# 5. 训练模型 (epochs=5, 每批64张, 分10%验证)
model.fit(train_images, train_labels,
          epochs=5,
          batch_size=64,
          validation_split=0.1)

# 6. 在测试集上评估
test_loss, test_acc = model.evaluate(test_images, test_labels)
print(f"\n测试集准确率: {test_acc:.4f}")

# 7. 预测单张图片示例 (测试集第一张)
sample = test_images[0:1]          # 取第一张, 保持4维
prediction = model.predict(sample)
predicted_digit = np.argmax(prediction[0])
print(f"预测数字: {predicted_digit}, 真实标签: {test_labels[0]}")
model.save('my_model.keras')