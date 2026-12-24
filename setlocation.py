"""Choose a site's city/area once. Usage: python setlocation.py <url>"""
import sys
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

url = sys.argv[1]
name = "state_" + urlparse(url).netloc.replace("www.", "") + ".json"
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    context.new_page().goto(url, timeout=60000)
    input("Choose your city/area in the browser, wait for the menu, then press Enter here... ")
    context.storage_state(path=name)
    browser.close()
print("Saved", name)
