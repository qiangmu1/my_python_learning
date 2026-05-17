import os
import threading
import time
import uiautomator2 as u2
from PIL import Image
# 连接设备
WIDTH=1080
HEIGHT=2400
d = u2.connect()
def key_click(i):
    while 1:
        d.screenshot('img.png')
        image = Image.open('img.png')
        x = i * 0.25 + 0.125
        y = 0.8
        if sum(image.getpixel((int(WIDTH * x), int(HEIGHT * y)))) <100:
            d.click(x, y)
            time.sleep(0.05)
thread=[]
for i in range(4):
    func=threading.Thread(target=key_click, args=(i,))
    thread.append(func)
    func.start()
