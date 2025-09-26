from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Navigate to login page
        page.goto("https://opensource-demo.orangehrmlive.com/")

        # Locate username field and enter "Admin"
        page.fill("input[name='username']", "Admin")

        # Locate password field and enter "admin123"
        page.fill("input[name='password']", "admin123")

        # Locate login button and click it
        page.click("button[type='submit']")

        # Wait for Dashboard page to load
        page.wait_for_selector("h6:has-text('Dashboard')")

        # Print page title and success message
        print("Page Title:", page.title())
        print("Login Successful ✅")

        # Pause for 3 seconds before closing
        page.wait_for_timeout(3000)

        # Close browser
        browser.close()

if __name__ == "__main__":
    run()
