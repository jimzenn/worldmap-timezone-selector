from playwright.sync_api import sync_playwright

def debug():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://localhost:4173/")

        page.wait_for_selector('svg.map-svg')
        la_path = page.locator('path[data-tz-id="America/Los_Angeles"]')
        la_path.click()

        # Wait for the text to change
        page.wait_for_selector('text="Selected Timezone: America/Los_Angeles"')

        # Get fill of America/Los_Angeles
        la_fill = la_path.get_attribute('fill')
        print(f"LA fill: {la_fill}")

        # Get fill of Europe/London
        lon_path = page.locator('path[data-tz-id="Europe/London"]')
        lon_fill = lon_path.get_attribute('fill')
        print(f"London fill: {lon_fill}")

        browser.close()

if __name__ == "__main__":
    debug()
