import  pyautogui as pa
from pyautogui import moveTo, write
t='lxml'
moveTo(250,1284)
pa.click(250,1284)
write(f"pip install {t}")
pa.press("Enter")