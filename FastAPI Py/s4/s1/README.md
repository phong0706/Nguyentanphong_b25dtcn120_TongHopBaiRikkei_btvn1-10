# Báo cáo Bài tập: Sửa lỗi API lấy chi tiết sản phẩm
**Format nộp bài:** `[Tên Lớp]_[Môn Học]_[Session02]_Ex01`  
**Folder chứa code:** `s1`

---

## Phần 1: Phân tích lỗi

### 1. Khi gọi `GET /products/1`, vì sao API trả về `404 Not Found`?
**Nguyên nhân:**  
Do router đang định nghĩa chuỗi đường dẫn tĩnh `"/products/product_id"`. FastAPI sẽ hiểu đây là một đường dẫn cố định chứa chuỗi ký tự `"product_id"`.  
Khi client gửi yêu cầu đến `GET /products/1`, FastAPI tìm kiếm một route khớp chính xác với `"/products/1"`. Vì không có route nào như vậy (chỉ có route tĩnh là `/products/product_id`), hệ thống sẽ trả về mã trạng thái **`404 Not Found`**.

### 2. Dòng code nào đang khai báo sai Path Parameter?
Dòng code khai báo sai là dòng định nghĩa route:
```python
@app.get("/products/product_id")
```

### 3. Vì sao `/products/product_id` không phải là Path Parameter?
Vì thiếu cặp dấu ngoặc nhọn `{}` bao quanh tham số.  
Trong FastAPI, cú pháp chuẩn để khai báo một Path Parameter (tham số đường dẫn) là đặt tên tham số đó bên trong cặp dấu ngoặc nhọn `{}` ngay tại chuỗi URL path. Nếu không có cặp ngoặc nhọn này, FastAPI sẽ coi đó là một phân đoạn đường dẫn tĩnh (static path segment).

### 4. Endpoint đúng cần sửa thành gì?
Endpoint đúng cần có dạng:
```python
@app.get("/products/{product_id}")
```

---

## Phần 2: Source Code sau khi sửa (`s1/main.py`)

Dưới đây là mã nguồn hoàn chỉnh đã sửa lỗi:

```python
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse

app = FastAPI()

# Danh sách sản phẩm mẫu
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

# Sửa thành @app.get("/products/{product_id}") để dùng Path Parameter
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    # Trả về mã lỗi 404 và thông báo rõ ràng khi không tìm thấy
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"message": "Không tìm thấy sản phẩm"}
    )
```

---

## Phần 3: Kết quả Kiểm thử (Test Cases)

Dưới đây là kết quả kiểm thử chạy qua bộ test tự động (`s1/test_main.py`):

1. **`GET /products/1`**
   - **Kết quả mong muốn:** Trả về sản phẩm "Laptop Dell" (status `200`)
   - **Thực tế:** Trả về `{"id": 1, "name": "Laptop Dell", "price": 15000000}` (Status `200 OK`) - **ĐẠT**

2. **`GET /products/2`**
   - **Kết quả mong muốn:** Trả về sản phẩm "Chuột Logitech" (status `200`)
   - **Thực tế:** Trả về `{"id": 2, "name": "Chuột Logitech", "price": 350000}` (Status `200 OK`) - **ĐẠT**

3. **`GET /products/10`**
   - **Kết quả mong muốn:** Trả về thông báo không tìm thấy (status `404`)
   - **Thực tế:** Trả về `{"message": "Không tìm thấy sản phẩm"}` (Status `404 Not Found`) - **ĐẠT**

4. **`GET /products/abc`**
   - **Kết quả mong muốn:** FastAPI báo lỗi validate vì `product_id` phải là `int` (status `422`)
   - **Thực tế:** Trả về lỗi validation tự động từ FastAPI với mã lỗi `422 Unprocessable Entity` (thông báo lỗi validate `int_parsing`) - **ĐẠT**
