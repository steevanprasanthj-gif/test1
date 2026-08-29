import pyautogui
import time

pyautogui.FAILSAFE=True
pyautogui.PAUSE=0.5

print ("open the chrome")
time.sleep(2)

pyautogui.hotkey('win','r')
time.sleep(2)

pyautogui.write('https://www.google.com/')
time.sleep(2)

pyautogui.press('enter')
time.sleep(3)
print ("go to chrome")

pyautogui.hotkey('ctrl','t', interval=1)
time.sleep(1)

pyautogui.write('https://www.accuweather.com/en/in/india-weather')

pyautogui.press('enter')
time.sleep(2)

#pyautogui.hotkey('ctrl', 'a')
#time.sleep(2)

#pyautogui.hotkey('ctrl', 'c')
#time.sleep(2)


