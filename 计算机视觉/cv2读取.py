import matplotlib
import cv2
import time
import numpy as np
import matplotlib.pyplot as plt
image=cv2.imread(r"C:\Users\29787\Pictures\Screenshots\1.png")
cv2.imshow("image", image)
cv2.waitKey(100)
time.sleep(2)
cv2.destroyAllWindows()