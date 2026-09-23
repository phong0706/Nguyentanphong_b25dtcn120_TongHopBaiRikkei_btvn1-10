import os
import sys
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import app, courses

client = TestClient(app)

def test_get_courses_all():
    response = client.get("/courses")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3
    assert data[0]["code"] == "PY101"
    assert data[1]["code"] == "API101"
    assert data[2]["code"] == "JV101"

def test_get_courses_filters():
    response = client.get("/courses?keyword=python")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["code"] == "PY101"

    response = client.get("/courses?min_fee=3000000")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

    response = client.get("/courses?max_fee=3000000")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

    response = client.get("/courses?keyword=basic&min_fee=2500000&max_fee=3500000")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

    response = client.get("/courses?keyword=unknown")
    assert response.status_code == 200
    assert len(response.json()) == 0

def test_get_course_detail():
    response = client.get("/courses/1")
    assert response.status_code == 200
    assert response.json()["code"] == "PY101"

    response = client.get("/courses/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Course not found"

def test_create_course_success():
    initial_len = len(courses)
    payload = {
        "code": "TS101",
        "name": "TypeScript Basic",
        "duration": 15,
        "fee": 1500000
    }
    response = client.post("/courses", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 4
    assert data["code"] == "TS101"
    assert len(courses) == initial_len + 1
    courses.pop()

def test_create_course_validation():
    payload = {
        "code": "PY101",
        "name": "New Python Course",
        "duration": 30,
        "fee": 3000000
    }
    response = client.post("/courses", json=payload)
    assert response.status_code == 400
    assert response.json()["detail"] == "Mã khóa học đã tồn tại"

    payload = {
        "code": "NEW101",
        "name": "   ",
        "duration": 30,
        "fee": 3000000
    }
    response = client.post("/courses", json=payload)
    assert response.status_code == 422

    payload = {
        "code": "NEW101",
        "name": "New Course",
        "duration": 0,
        "fee": 3000000
    }
    response = client.post("/courses", json=payload)
    assert response.status_code == 422

    payload = {
        "code": "NEW101",
        "name": "New Course",
        "duration": 10,
        "fee": -100
    }
    response = client.post("/courses", json=payload)
    assert response.status_code == 422

def test_update_course():
    payload = {
        "code": "JV102",
        "name": "Java Advanced",
        "duration": 45,
        "fee": 4500000
    }
    response = client.put("/courses/3", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["code"] == "JV102"
    assert data["name"] == "Java Advanced"
    assert data["duration"] == 45
    assert data["fee"] == 4500000

    payload = {
        "code": "JV102",
        "name": "Java Advanced Updated",
        "duration": 50,
        "fee": 4600000
    }
    response = client.put("/courses/3", json=payload)
    assert response.status_code == 200
    assert response.json()["name"] == "Java Advanced Updated"

    payload = {
        "code": "PY101",
        "name": "Attempting Duplicate",
        "duration": 30,
        "fee": 3000000
    }
    response = client.put("/courses/3", json=payload)
    assert response.status_code == 400
    assert response.json()["detail"] == "Mã khóa học đã tồn tại"

    response = client.put("/courses/999", json=payload)
    assert response.status_code == 404

def test_delete_course():
    initial_len = len(courses)
    response = client.delete("/courses/2")
    assert response.status_code == 200
    assert response.json()["message"] == "Xóa khóa học thành công"
    assert len(courses) == initial_len - 1

    response = client.delete("/courses/999")
    assert response.status_code == 404

def run_tests():
    try:
        test_get_courses_all()
        test_get_courses_filters()
        test_get_course_detail()
        test_create_course_success()
        test_create_course_validation()
        test_update_course()
        test_delete_course()
        print("Success")
    except AssertionError as e:
        sys.exit(1)
    except Exception as e:
        sys.exit(1)

if __name__ == "__main__":
    run_tests()
