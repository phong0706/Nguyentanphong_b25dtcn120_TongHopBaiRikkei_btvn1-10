import sys
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def run_tests():
    print("--- Running Test Cases for s2 ---")
    
    # 1. GET /orders/status/pending
    print("\n1. GET /orders/status/pending")
    response = client.get("/orders/status/pending")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["id"] == 1
    assert response.json()[1]["id"] == 4
    
    # 2. GET /orders/status/paid
    print("\n2. GET /orders/status/paid")
    response = client.get("/orders/status/paid")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["id"] == 2
    
    # 3. GET /orders/status/shipping
    print("\n3. GET /orders/status/shipping")
    response = client.get("/orders/status/shipping")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 400
    assert response.json()["message"] == "Trạng thái đơn hàng không hợp lệ"
    
    print("\n>>> ALL S2 TESTS PASSED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    run_tests()
