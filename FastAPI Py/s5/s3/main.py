from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]

courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]

registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int

@app.post("/registrations", status_code=status.HTTP_201_CREATED)
def create_registration(registration: RegistrationCreate):
    # 1. Kiểm tra student_id phải tồn tại
    student_exists = any(s["id"] == registration.student_id for s in students)
    if not student_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student not found"
        )

    # 2. Kiểm tra course_id phải tồn tại
    course = next((c for c in courses if c["id"] == registration.course_id), None)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course not found"
        )

    # 3. Kiểm tra trùng đăng ký (học viên đã đăng ký khóa học này chưa)
    for r in registrations:
        if r["student_id"] == registration.student_id and r["course_id"] == registration.course_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Student already registered this course"
            )

    # 4. Kiểm tra sĩ số của khóa học (Course capacity)
    current_count = sum(1 for r in registrations if r["course_id"] == registration.course_id)
    if current_count >= course["capacity"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course is full"
        )

    # 5. Đăng ký thành công
    new_registration = {
        "id": len(registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }
    registrations.append(new_registration)
    return {
        "message": "Register successfully",
        "data": new_registration
    }
