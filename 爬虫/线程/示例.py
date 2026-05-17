
import time
from time import sleep
import threading

from numpy.ma.core import append
x=0
#打印杨辉三角
def fb():
    global x
    print("开始执行",x,)
    start=time.time()
    print(x)
    x+=1
    sleep(0.1)
    end=time.time()
    print("结束了，用时",end-start)
for i in range(50):
    t=threading.Thread(target=fb,args=())
    t.start()
    t.join()


