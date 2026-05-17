import random
import time
from matplotlib import pyplot
# 导入pyplot之后，立刻加这两行
from matplotlib import pyplot
pyplot.rcParams['font.sans-serif'] = ['SimHei']  # 指定默认字体为“黑体”（支持中文）
pyplot.rcParams['axes.unicode_minus'] = False    # 解决负号显示为方块的问题
list1=["第{}个人".format(i) for i in range(20)]
list2=[random.uniform(10,20) for i in range(20) ]
pyplot.figure(figsize=(10,5))
pyplot.plot(range(20),list2)
pyplot.xticks(range(20),list1,rotation=30)
pyplot.xlabel("人的序号")
pyplot.ylabel("温度")

pyplot.show()
time.sleep(3)


