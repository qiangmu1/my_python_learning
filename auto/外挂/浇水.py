import pyautogui
import pyautogui as pa
import time
# while True:
#     time.sleep(1)
#     all_location = list(pa.locateAllOnScreen("缺水.png",confidence=0.5,grayscale=True))
#     for i in all_location:
#         p=pyautogui.locateOnScreen("水壶.png")
#         pa.click(pa.center(p))
#         pa.moveTo(pa.center(i))
#         pa.click()
time.sleep(3)
p=pa.locateOnScreen("水壶.png")
pa.click(pa.center(p))

