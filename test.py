import pyautogui
import pyperclip
import time

time.sleep(2)  # gives you time to switch to desktop

# Open Run dialog
pyautogui.hotkey('win', 'r')
time.sleep(1)  # wait for Run to open

# Type CMD and press Enter
pyautogui.write("cmd")
pyautogui.press('enter')
time.sleep(2)  # wait for CMD to open

# Your full command
command = r'image-understand C:\Users\bismi\Downloads\pyduino\logo.png --use-python C:\Users\bismi\AppData\Local\Programs\Python\Python310\python.exe --caption --caption-model C:\Users\bismi\Downloads\image-understand\models\blip-image-captioning-large --ocr --ocr-lang eng --save-non-vision caption.txt'

# Use pyperclip to safely paste the command
pyperclip.copy(command)
pyautogui.hotkey('ctrl', 'v')
pyautogui.press('enter')
