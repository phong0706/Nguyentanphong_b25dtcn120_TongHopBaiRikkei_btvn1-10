from typing import Optional
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse

app = FastAPI()

# Danh sách khóa học ban đầu
courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

# API 1: Lấy danh sách khóa học
@app.get("/courses")
def get_all_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

# API 2: Lọc khóa học bằng Query Parameters
@app.get("/courses/search")
def search_courses(
    mode: Optional[str] = None,
    category: Optional[str] = None
):
    filtered_courses = courses
    
    # Lọc theo mode nếu có
    if mode is not None and mode.strip() != "":
        filtered_courses = [
            c for c in filtered_courses if c["mode"].lower() == mode.strip().lower()
        ]
        
    # Lọc theo category nếu có
    if category is not None and category.strip() != "":
        filtered_courses = [
            c for c in filtered_courses if c["category"].lower() == category.strip().lower()
        ]
        
    return {
        "message": "Tìm kiếm khóa học thành công",
        "data": filtered_courses
    }

# API 3: Lấy chi tiết khóa học bằng Path Parameters
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
            
    # Trả về mã lỗi 404 và message không tìm thấy
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "message": "Không tìm thấy khóa học"
        }
    )
