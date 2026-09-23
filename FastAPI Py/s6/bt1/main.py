from fastapi import FastAPI, HTTPException, status, Query
from pydantic import BaseModel, field_validator
from typing import List, Optional

app = FastAPI()

class Course(BaseModel):
    id: int
    code: str
    name: str
    duration: int
    fee: int

class CourseCreate(BaseModel):
    code: str
    name: str
    duration: int
    fee: int

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError('Tên không được rỗng')
        return v.strip()

    @field_validator('code')
    @classmethod
    def validate_code(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError('Mã không được rỗng')
        return v.strip()

    @field_validator('duration')
    @classmethod
    def validate_duration(cls, v: int) -> int:
        if v <= 0:
            raise ValueError('Thời lượng phải lớn hơn 0')
        return v

    @field_validator('fee')
    @classmethod
    def validate_fee(cls, v: int) -> int:
        if v < 0:
            raise ValueError('Học phí phải lớn hơn hoặc bằng 0')
        return v

class CourseUpdate(BaseModel):
    code: str
    name: str
    duration: int
    fee: int

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError('Tên không được rỗng')
        return v.strip()

    @field_validator('code')
    @classmethod
    def validate_code(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError('Mã không được rỗng')
        return v.strip()

    @field_validator('duration')
    @classmethod
    def validate_duration(cls, v: int) -> int:
        if v <= 0:
            raise ValueError('Thời lượng phải lớn hơn 0')
        return v

    @field_validator('fee')
    @classmethod
    def validate_fee(cls, v: int) -> int:
        if v < 0:
            raise ValueError('Học phí phải lớn hơn hoặc bằng 0')
        return v

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

def find_course_by_id(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            return c
    return None

@app.get("/courses", response_model=List[Course])
def get_courses(
    keyword: Optional[str] = Query(None),
    min_fee: Optional[int] = Query(None),
    max_fee: Optional[int] = Query(None)
):
    filtered_courses = courses
    if keyword:
        keyword_lower = keyword.lower()
        filtered_courses = [
            c for c in filtered_courses
            if keyword_lower in c["name"].lower() or keyword_lower in c["code"].lower()
        ]
    if min_fee is not None:
        filtered_courses = [c for c in filtered_courses if c["fee"] >= min_fee]
    if max_fee is not None:
        filtered_courses = [c for c in filtered_courses if c["fee"] <= max_fee]
    return filtered_courses

@app.get("/courses/{course_id}", response_model=Course)
def get_course(course_id: int):
    course = find_course_by_id(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@app.post("/courses", response_model=Course, status_code=status.HTTP_201_CREATED)
def create_course(course_in: CourseCreate):
    if any(c["code"].lower() == course_in.code.lower() for c in courses):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã khóa học đã tồn tại"
        )
    
    new_id = max([c["id"] for c in courses]) + 1 if courses else 1
    new_course = {
        "id": new_id,
        "code": course_in.code,
        "name": course_in.name,
        "duration": course_in.duration,
        "fee": course_in.fee
    }
    courses.append(new_course)
    return new_course

@app.put("/courses/{course_id}", response_model=Course)
def update_course(course_id: int, course_in: CourseUpdate):
    course = find_course_by_id(course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    if any(c["code"].lower() == course_in.code.lower() and c["id"] != course_id for c in courses):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã khóa học đã tồn tại"
        )
    
    course["code"] = course_in.code
    course["name"] = course_in.name
    course["duration"] = course_in.duration
    course["fee"] = course_in.fee
    return course

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    course = find_course_by_id(course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    courses.remove(course)
    return {"message": "Xóa khóa học thành công"}
