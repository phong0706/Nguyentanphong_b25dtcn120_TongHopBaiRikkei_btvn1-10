# FastAPI Final Course Project - Blog Management System

Dự án mẫu tổng hợp đầy đủ các kiến thức từ **Session 8** đến **Session 23** của chương trình học FastAPI. 

Dự án triển khai một **Hệ thống Quản lý Bài viết & Danh mục (Blog Management System)** với đầy đủ các tính năng: xác thực người dùng JWT, phân quyền Admin/User, chuẩn hóa phản hồi và xử lý lỗi, quan hệ database (1-nhiều), tải lên tệp ảnh bìa bài viết (File Upload/Form Data), middleware ghi nhật ký, cấu hình CORS và đặc biệt tích hợp **giao diện người dùng Web SPA (Single Page Application)** cao cấp.

---

## 📂 Cấu trúc Thư mục Dự án (Session 14)

Dự án được cấu trúc theo chuẩn chuyên nghiệp, chia nhỏ các tầng trách nhiệm:

```text
app/
├── api/
│   ├── endpoints/
│   │   ├── auth.py         # Đăng ký, đăng nhập & lấy profile cá nhân
│   │   ├── categories.py   # Quản lý danh mục (Admin-only)
│   │   ├── posts.py        # Quản lý bài viết (Form Data & File Upload)
│   │   └── users.py        # Thao tác liên quan đến User (Admin-only)
│   ├── api.py              # Đăng ký các router chính
│   └── deps.py             # Quản lý Dependency Injection (Database, Auth, Admin roles)
├── core/
│   ├── config.py           # Cấu hình dự án (Pydantic Settings, JWT, CORS)
│   ├── database.py         # Kết nối SQLAlchemy, engine, Session local
│   ├── exceptions.py       # Custom exceptions & global handlers (Session 8)
│   ├── middleware.py       # Custom log middleware & headers (Session 21, 22)
│   ├── response.py         # Cấu trúc JSON chuẩn hóa (Session 8)
│   └── security.py         # Mã hóa mật khẩu (Bcrypt) & quản lý JWT
├── crud/                   # Tầng xử lý thao tác với database (CRUD)
│   ├── category.py
│   ├── post.py
│   └── user.py
├── models/                 # SQLAlchemy DB Models (Session 10, 16)
│   ├── base.py
│   ├── category.py
│   ├── post.py
│   └── user.py
├── schemas/                # Pydantic Schemas cho validation (Session 12)
│   ├── category.py
│   ├── post.py
│   ├── response.py
│   └── user.py
├── main.py                 # File chạy chính của ứng dụng
static/                     # Các tài nguyên giao diện Frontend SPA
├── css/
│   └── style.css           # File CSS phong cách Glassmorphism (Dark Mode)
├── js/
│   └── app.js              # File JS xử lý tương tác AJAX, gọi API, lưu Token
├── uploads/                # Lưu trữ file upload (Session 23)
└── index.html              # File HTML chính của giao diện SPA
requirements.txt            # Danh sách thư viện phụ thuộc
run.py                      # File script chạy nhanh uvicorn server
```

---

## 🛠️ Tích hợp Kiến thức Từng Session

1. **Chuẩn hóa phản hồi & Xử lý lỗi (Session 8)**:
   - Các API phản hồi đều tuân theo chuẩn JSON chung: `{"success": bool, "message": str, "data": dict/list}` thông qua hàm `success_response` và `error_response` trong [response.py](file:///p:/RIKKEI/python/tesst/app/core/response.py).
   - Đăng ký exception handlers trong [main.py](file:///p:/RIKKEI/python/tesst/app/main.py) để bắt lỗi validation đầu vào của Pydantic (422) và các lỗi runtime khác, chuyển đổi chúng thành dạng JSON thân thiện.

2. **Kết nối DB & CRUD với SQLAlchemy ORM (Session 10, 11, 12, 13)**:
   - Sử dụng SQLite để tự chứa dữ liệu dự án.
   - Cấu hình session và engine trong [database.py](file:///p:/RIKKEI/python/tesst/app/core/database.py).
   - Cung cấp database session (`Session = Depends(get_db)`) thông qua Dependency Injection tại [deps.py](file:///p:/RIKKEI/python/tesst/app/api/deps.py).
   - Tự động tạo bảng khi chạy ứng dụng và seed sẵn một tài khoản Admin mặc định (`admin@example.com` / `admin123`).

3. **Thiết lập Quan hệ giữa các bảng (Session 16, 17)**:
   - `User` có quan hệ 1-nhiều với `Post` (`relationship("Post", back_populates="author")`).
   - `Category` có quan hệ 1-nhiều với `Post` (`relationship("Post", back_populates="category")`).
   - `Post` có khoá ngoại liên kết tới `User` (`user_id`) và `Category` (`category_id`).

4. **Security - Đăng ký, Đăng nhập & JWT (Session 18, 19)**:
   - Mã hoá mật khẩu người dùng với thư viện `bcrypt`.
   - Tạo mã JWT chứa email người dùng và cấu hình thời hạn hết hạn.
   - Sử dụng `OAuth2PasswordBearer` để trích xuất token tự động trong header và xác thực.

5. **Authorization, Middleware & CORS (Session 21, 22)**:
   - Middleware: Đo thời gian thực thi request và log thông tin chi tiết (method, path, status, thời gian) tại [middleware.py](file:///p:/RIKKEI/python/tesst/app/core/middleware.py).
   - CORS: Bật cấu hình CORS cho phép các nguồn bên ngoài gọi API (trong [main.py](file:///p:/RIKKEI/python/tesst/app/main.py)).
   - Authorization: Dependency `get_current_active_admin` kiểm tra xem người dùng có vai trò `admin` hay không. Chặn quyền quản lý danh mục và đổi quyền user nếu không phải admin. Người dùng thường chỉ sửa/xoá được bài viết do chính họ tạo ra.

6. **Form Data, Tải lên file & Giao diện SPA (Session 23)**:
   - Thao tác tạo mới bài viết (`POST /posts`) và cập nhật bài viết (`PUT /posts/{id}`) sử dụng định dạng `Form` để nhận dữ liệu dạng text (`title`, `content`, `category_id`) đồng thời nhận file tải lên (`UploadFile` đại diện cho cover_image).
   - File được lưu trong thư mục `static/uploads/` và được mount tĩnh thông qua `app.mount("/static", ...)` để có thể truy cập qua đường link trực tiếp (ví dụ: `http://localhost:8000/static/uploads/filename.png`).
   - Tích hợp một SPA đẹp mắt ngay tại đường dẫn `/` để người dùng có thể thực hiện đăng nhập, đăng ký, đăng bài viết, chọn ảnh từ máy tính để đăng, lọc bài viết theo danh mục, quản lý danh mục và xóa bài viết trực quan.

---

## 🚀 Hướng dẫn Cài đặt & Chạy ứng dụng

### 1. Chuẩn bị môi trường & Cài đặt thư viện
Hãy chạy các lệnh sau trong terminal tại thư mục dự án:

```bash
# Tạo môi trường ảo (khuyên dùng)
python -m venv venv

# Kích hoạt môi trường ảo
# Trên Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Trên Windows (CMD):
.\venv\Scripts\activate.bat
# Trên macOS/Linux:
source venv/bin/activate

# Cài đặt các thư viện cần thiết
pip install -r requirements.txt
```

### 2. Chạy ứng dụng
Khởi chạy máy chủ phát triển Uvicorn bằng cách chạy script [run.py](file:///p:/RIKKEI/python/tesst/run.py):

```bash
python run.py
```

Máy chủ sẽ khởi chạy tại địa chỉ: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 📝 Sử dụng Giao diện Web SPA tương tác

Khi truy cập [http://127.0.0.1:8000](http://127.0.0.1:8000) trên trình duyệt, bạn sẽ được chào mừng bởi giao diện Web Hub tối giản, hiện đại (Dark Mode với Glassmorphism):

### 1. Trải nghiệm quyền Khách (Guest)
- Khi chưa đăng nhập, bạn vẫn có thể đọc toàn bộ bài viết mới nhất ở trang chủ.
- Bạn có thể chuyển đổi giữa các tab danh mục để lọc bài viết tương ứng.

### 2. Trải nghiệm quyền Người dùng (User)
- Bấm vào nút **Login / Register** góc trên bên phải.
- Chuyển sang **Register** để đăng ký một tài khoản mới (ví dụ: `van-a@example.com` / mật khẩu `123456`).
- Sau khi đăng ký thành công, hãy đăng nhập. Giao diện Sidebar sẽ hiện bảng **Create Blog Post**.
- Bạn có thể nhập tiêu đề, chọn danh mục, điền nội dung và **chọn một file hình ảnh từ máy tính** làm ảnh bìa (có xem trước ảnh - Live Preview). Bấm **Publish Post** để đăng tải. Bài viết của bạn sẽ ngay lập tức hiển thị trên bảng tin chính!
- Bạn có thể xóa bài viết do chính mình đăng bằng nút **Delete** trên bài viết đó.

### 3. Trải nghiệm quyền Quản trị (Admin)
- Đăng nhập bằng tài khoản admin mặc định:
  - **Email**: `admin@example.com`
  - **Mật khẩu**: `admin123`
- Sau khi đăng nhập, góc phải trên sẽ hiển thị huy hiệu **ADMIN**.
- Trên Sidebar bên trái, một bảng điều khiển bổ sung **Create Category** (Tạo danh mục) sẽ hiện lên (bảng này ẩn hoàn toàn với User thường).
- Bạn có thể tạo các danh mục mới (ví dụ: `Python`, `Web Development`). Danh mục mới tạo sẽ ngay lập tức xuất hiện trong danh sách lựa chọn của Post Creator và hàng ngang các nút lọc tin tức ở giữa trang!
- Admin có quyền xóa bất kỳ bài viết nào trên hệ thống.

---

## 📝 Tài liệu API tương tác (Swagger UI)

Bên cạnh giao diện người dùng, bạn vẫn có thể kiểm thử thô API tại:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
