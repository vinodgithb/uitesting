from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    #open browser and launch it
    browser=p.chromium.launch()
    page=browser.new_page()

    #enter the target url
    page.goto("https://www.google.com/")
    print(page.title())

    page.wait_for_timeout(3000)
    browser.close()
