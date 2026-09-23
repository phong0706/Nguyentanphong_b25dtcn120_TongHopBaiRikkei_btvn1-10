import sys
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def run_tests():
    print("--- Running Test Cases ---")
    
    # 1. GET /products/1
    print("\n1. GET /products/1")
    response = client.get("/products/1")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert response.json()["name"] == "Laptop Dell"
    
    # 2. GET /products/2
    print("\n2. GET /products/2")
    response = client.get("/products/2")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert response.json()["name"] == "Chuột Logitech"
    
    # 3. GET /products/10
    print("\n3. GET /products/10")
    response = client.get("/products/10")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 404
    assert response.json()["message"] == "Không tìm thấy sản phẩm"
    
    # 4. GET /products/abc
    print("\n4. GET /products/abc")
    response = client.get("/products/abc")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "int_parsing"
    
    print("\n>>> ALL TESTS PASSED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    run_tests()
