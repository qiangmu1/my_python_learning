import pyautogui
import pyperclip
import time
for i in range(15):
    text="注意手机消息"
    pyautogui.click(2048,1305)
    pyperclip.copy(text)
    time.sleep(0.05)
    pyautogui.click(2479,1447)
    pyautogui.hotkey('ctrl', 'v')
    pyautogui.press('enter')
    time.sleep(0.05)

  # 每次间隔下，避免太快出问题