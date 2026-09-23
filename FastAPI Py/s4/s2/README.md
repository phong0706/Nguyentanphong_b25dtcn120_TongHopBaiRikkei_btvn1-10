# Báo cáo Bài tập: Sửa lỗi API lọc đơn hàng theo trạng thái
**Format nộp bài:** `[Tên Lớp]_[Môn Học]_[Session02]_Ex02`  
**Folder chứa code:** `s2`

---

## Phần 1: Phân tích lỗi

### 1. Endpoint hiện tại có Path Parameter không?
**Trả lời:** Có. Đường dẫn `@app.get("/orders/status/{status}")` chứa phân đoạn động `{status}` được đặt trong dấu ngoặc nhọn `{}` nên nó có Path Parameter.

### 2. Path Parameter trong bài này là gì?
**Trả lời:** Path Parameter trong bài này là `status`.

### 3. Khi gọi `/orders/status/pending`, biến `status` nhận giá trị gì?
**Trả lời:** Biến `status` sẽ nhận giá trị kiểu chuỗi là `"pending"`.

### 4. Vì sao API hiện tại trả về sai dữ liệu?
**Trả lời:** Vì trong thân hàm xử lý `get_orders_by_status(status: str)`, lập trình viên đã không sử dụng giá trị của biến tham số `status` để lọc danh sách `orders` mà lại trả về trực tiếp toàn bộ mảng đơn hàng `orders`.

### 5. Dòng code nào đang khiến API bỏ qua giá trị `status`?
**Trả lời:** Dòng code khiến API bỏ qua giá trị `status` là dòng trả về ở cuối hàm:
```python
return orders
```

---

## Phần 2: Source Code sau khi sửa (`s2/main.py`)

```python
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse

app = FastAPI()

# Danh sách đơn hàng mẫu
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

# Các trạng thái đơn hàng hợp lệ theo yêu cầu nghiệp vụ
VALID_STATUSES = {"pending", "paid", "cancelled"}

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    # Kiểm tra tính hợp lệ của trạng thái đơn hàng
    if status not in VALID_STATUSES:
        return JSONResponse(
            status_code=400,
            content={"message": "Trạng thái đơn hàng không hợp lệ"}
        )
    
    # Lọc danh sách đơn hàng có status khớp với Path Parameter truyền vào
    filtered_orders = [order for order in orders if order["status"] == status]
    return filtered_orders
```

---

## Phần 3: Kết quả Kiểm thử (Test Cases)

Kiểm thử bằng TestClient của FastAPI đã xác nhận hệ thống trả về dữ liệu đúng nghiệp vụ:

1. **`GET /orders/status/pending`**
   - **Kết quả trả về:** Danh sách 2 đơn hàng có trạng thái `"pending"` (id = 1 và id = 4) - **ĐẠT**
2. **`GET /orders/status/paid`**
   - **Kết quả trả về:** Danh sách 1 đơn hàng có trạng thái `"paid"` (id = 2) - **ĐẠT**
3. **`GET /orders/status/shipping`**
   - **Kết quả trả về:** `{"message": "Trạng thái đơn hàng không hợp lệ"}` (Status `400 Bad Request`) - **ĐẠT**
