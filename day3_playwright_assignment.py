from playwright.sync_api import sync_playwright
from datetime import datetime

print ("starting the playwright automation script..")
print ("Script started at", datetime.now())
print("Launching the Browser")

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    print("Browser launched successfully")

    page = browser.new_page()

    print("New page created successfully")

    page.goto("https://www.cricbuzz.com/")

    page.wait_for_timeout(5000)

    print("Cricbuzz opened")# Click ENG vs PAK match

    page.get_by_text("ENG vs PAK", exact=False).first.click()

    page.wait_for_timeout(5000)

    print("ENG vs PAK match opened")

    page.screenshot(path="Score.png")

    print ("successfuly took Screenshot")

    browser.close()

    print("Script completed")
    