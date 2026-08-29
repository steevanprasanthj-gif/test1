import pyautogui
import time
import pyscreeze

# Open Windows Run
pyautogui.hotkey("win", "r")
time.sleep(2)

# Open google
pyautogui.write("https://www.google.com/")
pyautogui.press("enter")
time.sleep(2)

#  Open new tab
pyautogui.hotkey("ctrl", "t")
time.sleep(1)

# Open Google Finance
pyautogui.write ('https://www.google.com/finance/beta/', interval=0.1)
time.sleep(1)

pyautogui.hotkey('enter')
time.sleep(1)

pyautogui.click(200, 400)
time.sleep(2)


pyautogui.doubleClick(210, 400)
time.sleep(3)

pyautogui.hotkey('ctrl', 'c')
time.sleep(1)

pyautogui.tripleClick(210, 340, interval=0.1)
time.sleep(2)

pyautogui.hotkey('ctrl', 'c')
time.sleep(2)

pyautogui.tripleClick(210, 420, interval=0.1)
time.sleep(2)

pyautogui.hotkey('ctrl', 'c')
time.sleep(2)

# Take screenshot of the website
screenshot = pyautogui.screenshot()
screenshot.save('market_site.png')

time.sleep(1)


# Open Excel using Run
pyautogui.hotkey("win", "r")
time.sleep(2)

#Open Excel sheet
pyautogui.write("excel", interval=0.5)
pyautogui.press("enter")
time.sleep(8)

# Enter stock price scraping 
pyautogui.write('Date and Time', interval=0.5)
time.sleep(1)

pyautogui.press("tab", interval=0.2)
time.sleep(1)

pyautogui.write('Stock Type', interval=0.2)
time.sleep(1)

pyautogui.press("tab", interval=0.2)
time.sleep(1)

pyautogui.write('Value', interval=0.2)
time.sleep(1)

pyautogui.hotkey('enter', interval=0.2)
time.sleep(1)

pyautogui.hotkey("win", "v")
time.sleep(1)

pyautogui.hotkey('enter')
time.sleep(1)

pyautogui.hotkey("tab")
time.sleep(1)

pyautogui.hotkey('win','v')
time.sleep(1)

pyautogui.press('down')
time.sleep(1)

pyautogui.hotkey('enter')   
time.sleep(1)
pyautogui.hotkey("tab")
time.sleep(1)

pyautogui.hotkey('win','v')
time.sleep(1)

pyautogui.press('down')
time.sleep(1)
pyautogui.press('down')
time.sleep(1)

pyautogui.hotkey('enter')   
time.sleep(1)

# Save Excel file
pyautogui.hotkey("ctrl", "s")
time.sleep(1)

pyautogui.press('enter')

time.sleep(2)


# Close Excel
pyautogui.hotkey("alt", "f4")
time.sleep(2)

# Close browser
pyautogui.hotkey("alt", "f4")
time.sleep(2)

