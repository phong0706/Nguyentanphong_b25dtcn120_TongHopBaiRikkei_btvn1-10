import sys
from fastapi.testclient import TestClient
from main import app, products

client = TestClient(app)

def run_tests():
    print("--- Running Test Cases for s1 ---")
    
    # Reset products to initial state just in case
    initial_count = len(products)
    
    # 1. Thử tạo sản phẩm với mã trùng lặp (SP001) - Phải báo lỗi 400
    print("\n1. POST /products with duplicate code (SP001)")
    duplicate_payload = {
        "code": "SP001",
        "name": "Laptop Asus",
        "price": 18000000.0,
        "stock": 5
    }
    response = client.post("/products", json=duplicate_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    
    # Kiểm tra status code là 400 và thông báo lỗi đúng
    assert response.status_code == 400, f"Expected 400, got {response.status_code}"
    assert response.json()["detail"] == "Mã sản phẩm đã tồn tại", f"Expected 'Mã sản phẩm đã tồn tại', got {response.json()['detail']}"
    assert len(products) == initial_count, "Product count should not increase on failure"
    print("-> Test Case 1 Passed!")

    # 2. Tạo sản phẩm với mã mới hợp lệ (SP003) - Phải thành công với 201 Created
    print("\n2. POST /products with new unique code (SP003)")
    success_payload = {
        "code": "SP003",
        "name": "Keyboard Razer",
        "price": 1200000.0,
        "stock": 15
    }
    response = client.post("/products", json=success_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    
    # Kiểm tra status code là 201 và dữ liệu trả về chính xác
    assert response.status_code == 201, f"Expected 210, got {response.status_code}"
    assert response.json()["message"] == "Create product successfully"
    assert response.json()["data"]["code"] == "SP003"
    assert len(products) == initial_count + 1, "Product count should increase by 1"
    print("-> Test Case 2 Passed!")

    print("\n>>> ALL S1 TESTS PASSED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    run_tests()
