import sys
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def run_tests():
    print("--- Running Test Cases for s3 ---")
    
    # 1. Không truyền tham số -> Trả về tất cả sản phẩm
    print("\n1. GET /products (No params)")
    response = client.get("/products")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert len(response.json()) == 4
    
    # 2. Tìm kiếm theo keyword "mouse" (không phân biệt chữ hoa thường)
    print("\n2. GET /products?keyword=mOuSe")
    response = client.get("/products?keyword=mOuSe")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Mouse"
    
    # 3. Lọc theo max_price = 1000000
    print("\n3. GET /products?max_price=1000000")
    response = client.get("/products?max_price=1000000")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert len(response.json()) == 2  # Mouse (200k), Keyboard (500k)
    
    # 4. Kết hợp keyword="mouse" và max_price=300000
    print("\n4. GET /products?keyword=mouse&max_price=300000")
    response = client.get("/products?keyword=mouse&max_price=300000")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Mouse"
    
    # 5. Bẫy dữ liệu: max_price < 0
    print("\n5. GET /products?max_price=-1")
    response = client.get("/products?max_price=-1")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 400
    assert response.json()["detail"] == "max_price không được âm"
    
    print("\n>>> ALL S3 TESTS PASSED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    run_tests()
