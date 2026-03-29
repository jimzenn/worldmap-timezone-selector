from playwright.sync_api import sync_playwright

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://localhost:4173/")

        # Wait for SVG to render
        page.wait_for_selector('svg.map-svg')

        # Take initial screenshot
        page.screenshot(path="verification/map2_initial.png")

        # Click a different timezone (UTC-8)
        la_path = page.locator('path[data-tz-id="UTC-8"]')
        la_path.click()

        # Take second screenshot
        page.screenshot(path="verification/map2_clicked.png")

        browser.close()

if __name__ == "__main__":
    verify()
