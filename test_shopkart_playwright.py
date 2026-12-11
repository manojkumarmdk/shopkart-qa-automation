# ShopKart Day 2 - Playwright Test
# Install first: pip install playwright
# Then: playwright install chromium
from playwright.sync_api import sync_playwright
import os

current_folder = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(current_folder, "shopkart.html")
URL = "file:///" + html_path.replace("\\", "/")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto(URL)
    print("=== Playwright Test 1: Invalid Login ===")
    page.fill("#username", "manoj")
    page.fill("#password", "wrong123")
    page.click("#loginBtn")
    page.wait_for_timeout(500)
    print("Error Msg:", page.text_content("#loginError"))
    assert "Invalid" in page.text_content("#loginError")
    print("PASS: Invalid Login Shows Error")

    print("=== Playwright Test 2: Valid Login + Track Order ===")
    page.fill("#username", "manoj")
    page.fill("#password", "pass123")
    page.click("#loginBtn")
    page.wait_for_selector("#dashboardCard")
    print("PASS: Valid Login")

    page.click("#trackBtn")
    page.wait_for_timeout(500)
    print("Order Msg:", page.text_content("#orderMsg"))
    assert "Out for Delivery" in page.text_content("#orderMsg")
    print("PASS: Track Order")

    print("=== Playwright Test 3: Cancel Order ===")
    page.click("#cancelBtn")
    page.wait_for_timeout(500)
    print("Order Msg:", page.text_content("#orderMsg"))
    assert "Cancelled" in page.text_content("#orderMsg")
    print("PASS: Cancel Order")

    print("\nAll Playwright Tests Passed!")
    browser.close()
