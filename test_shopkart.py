from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time, os

current_folder = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(current_folder, "shopkart.html")
URL = "file:///" + html_path.replace("\\", "/")
print("Opening:", URL)
print("File exists?", os.path.exists(html_path))

driver = webdriver.Chrome()
driver.maximize_window()
driver.get(URL)
wait = WebDriverWait(driver, 10)

print("=== ShopKart Test 1: Valid Login ===")
wait.until(EC.visibility_of_element_located((By.ID, "username")))
driver.find_element(By.ID, "username").send_keys("manoj")
driver.find_element(By.ID, "password").send_keys("pass123")
driver.find_element(By.ID, "loginBtn").click()
wait.until(EC.visibility_of_element_located((By.ID, "dashboardCard")))
print("PASS: Valid Login - Dashboard Visible")

print("=== ShopKart Test 2: Search iPhone ===")
driver.find_element(By.ID, "searchBox").send_keys("iPhone")
driver.find_element(By.ID, "searchBtn").click()
time.sleep(1)
msg = driver.find_element(By.ID, "searchMsg").text
print("Search Msg:", msg)
# FIXED: case-insensitive check - iphone vs iPhone
assert "iphone" in msg.lower()
print("PASS: Search")

print("=== ShopKart Test 3: Add to Cart + Coupon + Payment ===")
driver.find_elements(By.CLASS_NAME, "addBtn")[0].click()
time.sleep(0.5)
total = driver.find_element(By.ID, "cartTotal").text
print("Cart Total after Add:", total)
assert "70000" in total
print("PASS: Add to Cart")

driver.find_element(By.ID, "coupon").send_keys("SAVE10")
driver.find_element(By.ID, "applyCouponBtn").click()
time.sleep(0.5)
print("Coupon Msg:", driver.find_element(By.ID, "couponMsg").text)

driver.find_element(By.ID, "pincode").send_keys("560001")
driver.find_element(By.ID, "address").send_keys("Bengaluru")
driver.find_element(By.ID, "checkoutBtn").click()
time.sleep(0.5)
print("Checkout Msg:", driver.find_element(By.ID, "checkoutMsg").text)

driver.find_element(By.ID, "otp").send_keys("123456")
driver.find_element(By.ID, "payBtn").click()
time.sleep(1)
success = driver.find_element(By.ID, "paymentSuccess").text
print("Payment Msg:", success)
assert "Payment Successful" in success
print("PASS: Payment")

print("\nAll ShopKart Day 1 Tests Passed!")
driver.quit()
