import uvicorn
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from datetime import datetime, timezone
from typing import Any, Optional

app = FastAPI(
    title="Elearning Course API",
    description="Hệ thống quản lý khóa học trực tuyến với cấu trúc phản hồi chuẩn hóa.",
    version="1.0.0"
)

# ---------------------------------------------------------
# Simulated In-Memory Database
# ---------------------------------------------------------
courses_db = [
    {
        "id": 1,
        "course_name": "FastAPI Masterclass",
        "duration_hours": 32,
        "price": 1500000,
        "status": "active",
        "created_at": "2026-07-01T02:00:00Z"
    },
    {
        "id": 2,
        "course_name": "NextJS Next-Level",
        "duration_hours": 45,
        "price": 1800000,
        "status": "active",
        "created_at": "2026-07-01T03:15:00Z"
    }
]


# ---------------------------------------------------------
# Utility Helper Functions
# ---------------------------------------------------------
def get_iso_timestamp() -> str:
    """Tạo chuỗi thời gian chuẩn ISO 8601 định dạng UTC."""
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


# ---------------------------------------------------------
# Schemas & DTOs
# ---------------------------------------------------------
class CourseCreateSchema(BaseModel):
    course_name: str = Field(
        ..., 
        min_length=5, 
        description="Tên khóa học, tối thiểu 5 ký tự."
    )
    duration_hours: int = Field(
        ..., 
        gt=0, 
        description="Thời lượng học (giờ) phải lớn hơn 0."
    )
    price: int = Field(
        ..., 
        ge=0, 
        description="Học phí (VNĐ) phải lớn hơn hoặc bằng 0."
    )

    class Config:
        json_schema_extra = {
            "example": {
                "course_name": "Spring Boot Security Pro",
                "duration_hours": 50,
                "price": 2500000
            }
        }


class StandardResponseModel(BaseModel):
    statusCode: int
    message: str
    data: Optional[Any] = None
    error: Optional[str] = None
    timestamp: str
    path: str


# ---------------------------------------------------------
# Custom Exceptions
# ---------------------------------------------------------
class BusinessException(Exception):
    def __init__(self, status_code: int, message: str, error_code: str, details: str):
        self.status_code = status_code
        self.message = message
        self.error_code = error_code
        self.details = details


# ---------------------------------------------------------
# Exception Handlers
# ---------------------------------------------------------
@app.exception_handler(BusinessException)
async def business_exception_handler(request: Request, exc: BusinessException):
    """Bẫy lỗi nghiệp vụ tập trung."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "message": exc.message,
            "data": None,
            "error": f"{exc.error_code}: {exc.details}",
            "timestamp": get_iso_timestamp(),
            "path": request.url.path
        }
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Bẫy các lỗi nhập liệu không khớp với kiểu dữ liệu của Pydantic (HTTP 422)."""
    errors_list = []
    for error in exc.errors():
        field_name = " -> ".join(str(loc) for loc in error["loc"] if loc != "body")
        errors_list.append(f"Trường [{field_name}]: {error['msg']}")
    
    combined_errors = "; ".join(errors_list)
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "statusCode": status.HTTP_422_UNPROCESSABLE_ENTITY,
            "message": "Lỗi: Dữ liệu đầu vào không hợp lệ hoặc thiếu trường bắt buộc!",
            "data": None,
            "error": f"ERR-VAL-01: {combined_errors}",
            "timestamp": get_iso_timestamp(),
            "path": request.url.path
        }
    )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Bẫy các lỗi hệ thống không lường trước được."""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "statusCode": status.HTTP_500_INTERNAL_SERVER_ERROR,
            "message": "Hệ thống gặp sự cố ngoài ý muốn!",
            "data": None,
            "error": f"ERR-SYS-99: {str(exc)}",
            "timestamp": get_iso_timestamp(),
            "path": request.url.path
        }
    )


# ---------------------------------------------------------
# API Endpoints
# ---------------------------------------------------------
@app.get(
    "/courses", 
    response_model=StandardResponseModel,
    summary="Lấy danh sách khóa học",
    description="API lấy danh sách toàn bộ khóa học hiện có trong hệ thống."
)
async def get_all_courses(request: Request):
    return {
        "statusCode": 200,
        "message": "Lấy danh sách khóa học thành công!",
        "data": courses_db,
        "error": None,
        "timestamp": get_iso_timestamp(),
        "path": request.url.path
    }


@app.post(
    "/courses", 
    response_model=StandardResponseModel,
    status_code=status.HTTP_201_CREATED,
    summary="Tạo mới khóa học",
    description="API tạo mới khóa học. Tự động kiểm tra trùng tên, gán trạng thái 'active' và tính ID tăng dần."
)
async def create_course(course_payload: CourseCreateSchema, request: Request):
    # Kiểm tra trùng tên khóa học (không phân biệt chữ hoa, chữ thường)
    name_exists = any(
        c["course_name"].strip().lower() == course_payload.course_name.strip().lower() 
        for c in courses_db
    )
    
    if name_exists:
        raise BusinessException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message="Lỗi: Tên khóa học này đã tồn tại trong danh mục đào tạo!",
            error_code="ERR-EDU-01",
            details="Course name duplicates an existing record in memory array."
        )

    # Sinh mã ID tăng dần tiếp theo
    new_id = max((c["id"] for c in courses_db), default=0) + 1
    
    new_course = {
        "id": new_id,
        "course_name": course_payload.course_name.strip(),
        "duration_hours": course_payload.duration_hours,
        "price": course_payload.price,
        "status": "active",
        "created_at": get_iso_timestamp()
    }
    
    courses_db.append(new_course)
    
    return {
        "statusCode": status.HTTP_201_CREATED,
        "message": "Tạo mới khóa học thành công!",
        "data": new_course,
        "error": None,
        "timestamp": get_iso_timestamp(),
        "path": request.url.path
    }


@app.delete(
    "/courses/{course_id}", 
    response_model=StandardResponseModel,
    summary="Xóa khóa học theo ID",
    description="API tìm kiếm khóa học theo ID và thực hiện xóa khỏi bộ nhớ."
)
async def delete_course_by_id(course_id: int, request: Request):
    target_index = -1
    for index, course in enumerate(courses_db):
        if course["id"] == course_id:
            target_index = index
            break

    if target_index == -1:
        raise BusinessException(
            status_code=status.HTTP_404_NOT_FOUND,
            message="Lỗi: Không tìm thấy mã khóa học yêu cầu để xóa!",
            error_code="ERR-EDU-02",
            details="Target course ID can not be found."
        )
    
    # Thực hiện xóa khóa học
    courses_db.pop(target_index)
    
    return {
        "statusCode": status.HTTP_200_OK,
        "message": "Xóa khóa học thành công!",
        "data": None,
        "error": None,
        "timestamp": get_iso_timestamp(),
        "path": request.url.path
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)