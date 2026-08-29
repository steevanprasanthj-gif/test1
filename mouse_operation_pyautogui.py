import pyautogui
import time

#Mouse Operations
pyautogui.moveTo(100, 100, duration=1)  # Move the mouse to (100, 100) over 1 second
pyautogui.leftClick(100,100, duration=1)
pyautogui.rightClick(100,100, duration=1)
pyautogui.doubleClick(100,100, duration=1)
pyautogui.middleClick(100,100, duration=1)
pyautogui.scroll(10)  # Scroll up 10 units
pyautogui.dragTo(200, 200, duration=1)  # Drag the mouse to (200, 200) over 1 second


  # Perform a left click