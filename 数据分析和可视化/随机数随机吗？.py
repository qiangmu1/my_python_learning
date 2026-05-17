import random
import time
sum1=0
random.seed(time.time())
t=int(input("大数定律样本值设定为："))
for i in range(t):

    sum1+=random.randint(0,1)
print(sum1/t)
