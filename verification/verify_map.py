from playwright.sync_api import sync_playwright

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://localhost:4173/")

        # Wait for SVG to render
        page.wait_for_selector('svg.map-svg')

        # Take initial screenshot
        page.screenshot(path="verification/map_initial.png")

        # Click a different timezone (America/Los_Angeles)
        # We can find it by the title element inside the path
        la_path = page.locator('path[data-tz-id="America/Los_Angeles"]')
        la_path.click()

        # Take second screenshot
        page.screenshot(path="verification/map_clicked.png")

        browser.close()

if __name__ == "__main__":
    verify()
