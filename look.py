from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(storage_state="state_devour.com.pk.json")
    page.goto("https://www.devour.com.pk/", timeout=60000)
    page.wait_for_timeout(10000)
    page.screenshot(path="devour.png")
    print(page.inner_text("body")[:2000])
    browser.close()
