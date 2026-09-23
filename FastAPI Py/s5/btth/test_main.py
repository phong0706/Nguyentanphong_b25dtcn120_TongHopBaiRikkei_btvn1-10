import sys
from fastapi.testclient import TestClient
from main import app, products

client = TestClient(app)

def run_tests():
    print("--- Running Test Cases for btth ---")
    
    # 1. Test case 1: Create: name = "Monitor", price = 2500000 -> Tạo thành công (201)
    print("\n1. POST /products - Valid product (Monitor, 2500000)")
    payload_ok = {
        "name": "Monitor",
        "price": 2500000.0
    }
    response = client.post("/products", json=payload_ok)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 201
    assert response.json()["message"] == "Create product successfully"
    assert response.json()["data"]["name"] == "Monitor"
    
    # 2. Test case 2: Create: name = "" -> Báo lỗi (400)
    print("\n2. POST /products - Empty name")
    payload_empty_name = {
        "name": "",
        "price": 100000.0
    }
    response = client.post("/products", json=payload_empty_name)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 400
    assert response.json()["detail"] == "Tên sản phẩm không được rỗng"

    # 3. Test case 3: Create: price = -1000 -> Báo lỗi (400)
    print("\n3. POST /products - Negative price")
    payload_negative_price = {
        "name": "Mouse Pad",
        "price": -1000.0
    }
    response = client.post("/products", json=payload_negative_price)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 400
    assert response.json()["detail"] == "Giá sản phẩm phải lớn hơn 0"

    # 4. Test case 4: Read: GET /products -> Trả về danh sách (200)
    print("\n4. GET /products")
    response = client.get("/products")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    # Danh sách ban đầu có 2, đã thêm 1 thành công (Monitor), tổng cộng = 3
    assert len(response.json()) == 3

    # 5. Test case 5: Delete: DELETE /products/1 -> Xóa thành công (200)
    print("\n5. DELETE /products/1")
    response = client.delete("/products/1")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert response.json()["message"] == "Delete product successfully"
    assert response.json()["data"]["id"] == 1

    # 6. Test case 6: Delete: DELETE /products/999 -> Product not found (404)
    print("\n6. DELETE /products/999")
    response = client.delete("/products/999")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"

    print("\n>>> ALL BTTH TESTS PASSED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    run_tests()
