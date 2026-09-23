import sys
from fastapi.testclient import TestClient
from main import app, enrollments

client = TestClient(app)

def run_tests():
    print("--- Running Test Cases for s2 ---")
    
    initial_count = len(enrollments)
    
    # 1. Thử đăng ký trùng: SV001 đăng ký course_id = 1 (đã có trong danh sách ban đầu)
    print("\n1. POST /enrollments with duplicate registration (SV001, course_id: 1)")
    duplicate_payload = {
        "student_id": "SV001",
        "course_id": 1
    }
    response = client.post("/enrollments", json=duplicate_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    
    assert response.status_code == 400, f"Expected 400, got {response.status_code}"
    assert response.json()["detail"] == "Học viên đã đăng ký khóa học này", f"Expected error message, got {response.json()['detail']}"
    assert len(enrollments) == initial_count, "Enrollment count should not increase on failure"
    print("-> Test Case 1 Passed!")

    # 2. Đăng ký mới hợp lệ: SV001 đăng ký course_id = 2 (chưa tồn tại)
    print("\n2. POST /enrollments with new registration (SV001, course_id: 2)")
    success_payload = {
        "student_id": "SV001",
        "course_id": 2
    }
    response = client.post("/enrollments", json=success_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    
    assert response.status_code == 201, f"Expected 201, got {response.status_code}"
    assert response.json()["message"] == "Enroll successfully"
    assert response.json()["data"]["student_id"] == "SV001"
    assert response.json()["data"]["course_id"] == 2
    assert len(enrollments) == initial_count + 1, "Enrollment count should increase by 1"
    print("-> Test Case 2 Passed!")

    print("\n>>> ALL S2 TESTS PASSED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    run_tests()
