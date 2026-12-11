# ShopKart Day 2 - API Testing (Fake Store API - like real E-commerce API)
# Install: pip install requests
import requests

print("=== API Test 1: Get All Products ===")
res = requests.get("https://fakestoreapi.com/products")
print("Status Code:", res.status_code)
assert res.status_code == 200
products = res.json()
print(f"PASS: Got {len(products)} products from API")

print("\n=== API Test 2: Get Single Product - ID 1 ===")
res2 = requests.get("https://fakestoreapi.com/products/1")
print("Status Code:", res2.status_code)
data = res2.json()
print("Product Title:", data['title'])
print("Price:", data['price'])
assert res2.status_code == 200
assert 'price' in data
print("PASS: Single Product API")

print("\n=== API Test 3: Add to Cart API ===")
cart_data = {"userId": 1, "date": "2026-12-11", "products": [{"productId": 1, "quantity": 2}]}
res3 = requests.post("https://fakestoreapi.com/carts", json=cart_data)
print("Status Code:", res3.status_code)
print("Cart Response:", res3.json())
assert res3.status_code in [200, 201]
print("PASS: Add to Cart API")

print("\nAll API Tests Passed! - This is API Testing for E-Commerce")
