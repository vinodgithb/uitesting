from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    #open browser and launch it
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()

    #enter the target url
    page.goto("https://demo.automationtesting.in/Index.html")

    #css selector
    # by id# by class

    emailtextbox = page.wait_for_selector('#email')
    emailtextbox.fill('test123@gmail.com')

    # Locate username field and enter "Admin"
    page.fill("input[name='username']", "Admin")

        # Locate password field and enter "admin123"
    page.fill("input[name='password']", "admin123")
        # Locate login button and click
    page.click("button[type='submit']")

    button = page.wait_for_selector('#enterimg')
    button.click()

    print(page.title())

    page.wait_for_timeout(3000)
    browser.close()
