# Báo cáo Bài tập tổng hợp: Xây dựng API quản lý khóa học
**Folder chứa code:** `btth`

---

## 1. Danh sách các API được xây dựng

### API 1: Lấy danh sách khóa học
- **Endpoint:** `GET /courses`
- **Mô tả:** Lấy toàn bộ danh sách khóa học hiện có trong hệ thống.
- **Phản hồi (Response) mẫu:**
  ```json
  {
    "message": "Lấy danh sách khóa học thành công",
    "data": [
      {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
      },
      ...
    ]
  }
  ```

### API 2: Lọc khóa học bằng Query Parameters
- **Endpoint:** `GET /courses/search`
- **Các Query Parameters:**
  - `mode` (Optional[str]): Hình thức học (`online` / `offline`).
  - `category` (Optional[str]): Nhóm khóa học (`backend` / `frontend`).
- **Quy tắc lọc:**
  - Nếu không truyền query: Trả về toàn bộ danh sách.
  - Nếu truyền `mode` hoặc `category`: Lọc theo trường tương ứng.
  - Nếu truyền cả hai: Lọc kết hợp (phải thỏa mãn cả hai điều kiện).
- **Phản hồi (Response) mẫu khi tìm kiếm thành công:**
  ```json
  {
    "message": "Tìm kiếm khóa học thành công",
    "data": [
      {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
      }
    ]
  }
  ```

### API 3: Lấy chi tiết khóa học bằng Path Parameters
- **Endpoint:** `GET /courses/{course_id}`
- **Path Parameter:** `course_id` (int - ID của khóa học).
- **Trường hợp tìm thấy:**
  - Trả về mã status `200 OK`.
  ```json
  {
    "message": "Tìm thấy khóa học",
    "data": {
      "id": 1,
      "name": "Python Basic",
      "category": "backend",
      "price": 3000000,
      "mode": "online"
    }
  }
  ```
- **Trường hợp không tìm thấy:**
  - Trả về mã status `404 Not Found`.
  ```json
  {
    "message": "Không tìm thấy khóa học"
  }
  ```

---

## 2. Mã nguồn triển khai (`btth/main.py`)

```python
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
```

---

## 3. Cách chạy và kiểm thử qua Swagger UI
1. Di chuyển vào thư mục `btth` và chạy lệnh uvicorn:
   ```bash
   uvicorn main:app --reload
   ```
2. Truy cập trình duyệt theo địa chỉ: `http://127.0.0.1:8000/docs` để mở Swagger UI.
3. Test các API trực quan bằng các nút **Try it out** trên giao diện Swagger.
