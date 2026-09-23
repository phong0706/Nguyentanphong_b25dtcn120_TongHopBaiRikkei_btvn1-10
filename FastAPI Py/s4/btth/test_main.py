import sys
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def run_tests():
    print("--- Running Test Cases for btth (API quản lý khóa học) ---")
    
    # 1. GET /courses (Lấy toàn bộ danh sách)
    print("\n1. GET /courses")
    response = client.get("/courses")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert response.json()["message"] == "Lấy danh sách khóa học thành công"
    assert len(response.json()["data"]) == 3
    
    # 2. GET /courses/search?mode=online
    print("\n2. GET /courses/search?mode=online")
    response = client.get("/courses/search?mode=online")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    data = response.json()["data"]
    assert len(data) == 2
    assert all(c["mode"] == "online" for c in data)
    
    # 3. GET /courses/search?category=backend
    print("\n3. GET /courses/search?category=backend")
    response = client.get("/courses/search?category=backend")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    data = response.json()["data"]
    assert len(data) == 2
    assert all(c["category"] == "backend" for c in data)
    
    # 4. GET /courses/search?mode=offline&category=backend
    print("\n4. GET /courses/search?mode=offline&category=backend")
    response = client.get("/courses/search?mode=offline&category=backend")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    data = response.json()["data"]
    assert len(data) == 1
    assert data[0]["id"] == 2
    
    # 5. GET /courses/1 (Tìm thấy)
    print("\n5. GET /courses/1")
    response = client.get("/courses/1")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 200
    assert response.json()["message"] == "Tìm thấy khóa học"
    assert response.json()["data"]["id"] == 1
    
    # 6. GET /courses/99 (Không tìm thấy)
    print("\n6. GET /courses/99")
    response = client.get("/courses/99")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 404
    assert response.json()["message"] == "Không tìm thấy khóa học"
    
    # 7. GET /courses/abc (Sai định dạng ID)
    print("\n7. GET /courses/abc")
    response = client.get("/courses/abc")
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 422
    
    print("\n>>> ALL BTTH TESTS PASSED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    run_tests()
