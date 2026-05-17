import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
import os
from torchvision import transforms,datasets
transform=transforms.Compose([
    transforms.Resize((128,128)),
    transforms.ToTensor()
])
test_transform=transforms.Compose([
    transforms.Resize((128,128)),
    transforms.ToTensor()
])

train_dataset=datasets.ImageFolder(root=r'C:\Users\29787\Desktop\pythonproject\deeplearning\hymenoptera_data\train',transform=transform)
test_dataset=datasets.ImageFolder(root=r'C:\Users\29787\Desktop\pythonproject\deeplearning\hymenoptera_data\val',transform=transform)
print(train_dataset.classes)
print(test_dataset.classes)
print(f"训练用图{len(train_dataset)}",'张')
print("测试用图{len(test_dataset))}",'张')
train_loader=DataLoader(train_dataset,batch_size=12,shuffle=True,num_workers=0)
test_loader=DataLoader(train_dataset,batch_size=10,shuffle=True,num_workers=0)

class AntBeeClassify(nn.Module):
    def __init__(self):
        super().__init__()
        # 卷积块1: 输入3通道，输出32通道，卷积核5x5（比16小得多）
        self.conv1 = nn.Conv2d(3, 32, kernel_size=5, padding=2)  # padding=2 保持尺寸不变
        self.relu1 = nn.ReLU()
        self.pool1 = nn.MaxPool2d(2, 2)  # 2x2 池化，尺寸减半

        # 卷积块2: 32 -> 64
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        self.relu2 = nn.ReLU()
        self.pool2 = nn.MaxPool2d(2, 2)

        # 卷积块3: 64 -> 128
        self.conv3 = nn.Conv2d(64, 128, kernel_size=3, padding=1)
        self.relu3 = nn.ReLU()
        self.pool3 = nn.MaxPool2d(2, 2)

        self._to_linear = None
        self._get_conv_output((3, 128, 128))
        # 全连接层
        self.fc1 = nn.Linear(self._to_linear, 256)
        self.relu4 = nn.ReLU()
        self.dropout = nn.Dropout(0.5)   # 防止过拟合
        self.fc2 = nn.Linear(256, 2)     # 二分类，输出2个值

    def _get_conv_output(self, shape):
        """计算卷积+池化后的总特征数"""
        dummy = torch.zeros(1, *shape)
        dummy = self.pool1(self.relu1(self.conv1(dummy)))
        dummy = self.pool2(self.relu2(self.conv2(dummy)))
        dummy = self.pool3(self.relu3(self.conv3(dummy)))
        self._to_linear = int(dummy.view(1, -1).size(1))

    def forward(self, x):
        x = self.pool1(self.relu1(self.conv1(x)))
        x = self.pool2(self.relu2(self.conv2(x)))
        x = self.pool3(self.relu3(self.conv3(x)))
        x = x.view(x.size(0), -1)  # 展平
        x = self.relu4(self.fc1(x))
        x = self.dropout(x)
        x = self.fc2(x)
        return x

# 实例化模型
model = AntBeeClassify()

# 损失函数和优化器
criterion = nn.CrossEntropyLoss()  # 二分类也用它
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 训练循环（简单版）
epochs = 20
for epoch in range(epochs):
    model.train()
    running_loss = 0.0
    for images, labels in train_loader:
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        running_loss += loss.item()
    print(f"Epoch {epoch + 1}, Loss: {running_loss / len(train_loader):.8f}")

# 测试准确率
model.eval()
correct = 0
total = 0
with torch.no_grad():
    for images, labels in test_loader:
        outputs = model(images)
        _, predicted = torch.max(outputs, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()
print(f"Test Accuracy: {100 * correct / total:.2f}%")



