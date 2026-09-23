import sys
from fastapi.testclient import TestClient
from main import app, registrations

client = TestClient(app)

def run_tests():
    print("--- Running Test Cases for s3 ---")
    
    # 1. Bẫy 1: Thử đăng ký trùng (student_id: 1, course_id: 1)
    print("\n1. POST /registrations - Duplicate registration (student_id: 1, course_id: 1)")
    duplicate_payload = {
        "student_id": 1,
        "course_id": 1
    }
    response = client.post("/registrations", json=duplicate_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already registered this course"
    print("-> Test Case 1 Passed!")

    # 2. Bẫy 2: Khóa học đã đủ sĩ số (student_id: 3, course_id: 1)
    # Khóa 1 có capacity = 2, và đã có 2 học viên (1 và 2) đăng ký.
    print("\n2. POST /registrations - Course is full (student_id: 3, course_id: 1)")
    full_payload = {
        "student_id": 3,
        "course_id": 1
    }
    response = client.post("/registrations", json=full_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 400
    assert response.json()["detail"] == "Course is full"
    print("-> Test Case 2 Passed!")

    # 3. Kiểm tra student_id không tồn tại (student_id: 99, course_id: 2)
    print("\n3. POST /registrations - Student not found (student_id: 99, course_id: 2)")
    no_student_payload = {
        "student_id": 99,
        "course_id": 2
    }
    response = client.post("/registrations", json=no_student_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 400
    assert response.json()["detail"] == "Student not found"
    print("-> Test Case 3 Passed!")

    # 4. Kiểm tra course_id không tồn tại (student_id: 3, course_id: 99)
    print("\n4. POST /registrations - Course not found (student_id: 3, course_id: 99)")
    no_course_payload = {
        "student_id": 3,
        "course_id": 99
    }
    response = client.post("/registrations", json=no_course_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 400
    assert response.json()["detail"] == "Course not found"
    print("-> Test Case 4 Passed!")

    # 5. Đăng ký thành công (student_id: 3, course_id: 2)
    print("\n5. POST /registrations - Success (student_id: 3, course_id: 2)")
    success_payload = {
        "student_id": 3,
        "course_id": 2
    }
    response = client.post("/registrations", json=success_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")
    assert response.status_code == 201
    assert response.json()["message"] == "Register successfully"
    assert response.json()["data"]["student_id"] == 3
    assert response.json()["data"]["course_id"] == 2
    print("-> Test Case 5 Passed!")

    print("\n>>> ALL S3 TESTS PASSED SUCCESSFULLY! <<<")

if __name__ == "__main__":
    run_tests()
