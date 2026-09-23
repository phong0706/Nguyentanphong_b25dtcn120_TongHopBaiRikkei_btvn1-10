# Báo cáo Bài tập: API tìm kiếm và lọc dữ liệu danh sách sản phẩm
**Format nộp bài:** `[Tên Lớp]_[Môn Học]_[Session02]_Ex03` (Vận dụng chuyên sâu)  
**Folder chứa code:** `s3`

---

## Phần 1: Báo cáo phân tích

### 1. Input của bài toán là gì?
- **Danh sách sản phẩm tĩnh (products list):** Chứa các thông tin: `id` (int), `name` (str), `price` (float/int).
- **Các Query Parameters:**
  - `keyword` (Optional[str]): Từ khóa tìm kiếm tên sản phẩm (không bắt buộc).
  - `max_price` (Optional[float]): Mức giá tối đa lọc sản phẩm (không bắt buộc).

### 2. Output mong muốn là gì?
- Danh sách các sản phẩm thỏa mãn điều kiện lọc:
  - Nếu không truyền tham số: Trả về toàn bộ danh sách sản phẩm.
  - Nếu truyền `keyword`: Trả về các sản phẩm có `name` chứa từ khóa (không phân biệt hoa/thường).
  - Nếu truyền `max_price`: Trả về các sản phẩm có `price` $\le$ `max_price`.
  - Nếu truyền cả hai: Trả về sản phẩm thỏa mãn đồng thời cả hai điều kiện trên.
- **Trường hợp lỗi:** Nếu `max_price < 0`, trả về mã lỗi `400 Bad Request` và thông báo `"detail": "max_price không được âm"`.

### 3. Đề xuất giải pháp xử lý bài toán
- Sử dụng framework **FastAPI**.
- Định nghĩa router với phương thức `GET` tại đường dẫn `/products`.
- Khai báo các tham số của hàm xử lý dưới dạng **Query Parameters** sử dụng thư viện `Query` của `fastapi` với giá trị mặc định là `None`.
- Thực hiện kiểm tra ràng buộc đầu vào (validation check) cho `max_price`.
- Sử dụng phương pháp lọc danh sách (list comprehension) trong Python để duyệt qua danh sách sản phẩm và giữ lại các sản phẩm thỏa mãn điều kiện lọc.

### 4. Thiết kế các bước xử lý bài toán
- **Bước 1:** Kiểm tra xem `max_price` có nhỏ hơn 0 hay không. Nếu có, phát sinh (raise) một lỗi `HTTPException` với `status_code=400` và `detail="max_price không được âm"`.
- **Bước 2:** Bắt đầu với danh sách sản phẩm ban đầu đầy đủ.
- **Bước 3:** Nếu `keyword` được truyền vào, chuẩn hóa từ khóa thành chuỗi viết thường `.lower()` và loại bỏ khoảng trắng dư thừa `.strip()`. Lọc và chỉ giữ lại sản phẩm có `name.lower()` chứa từ khóa này.
- **Bước 4:** Nếu `max_price` được truyền vào, lọc và chỉ giữ lại các sản phẩm có giá `price` nhỏ hơn hoặc bằng `max_price`.
- **Bước 5:** Trả về danh sách sản phẩm đã được lọc.

---

## Phần 2: Triển khai code (`s3/main.py`)

```python
from typing import Optional
from fastapi import FastAPI, HTTPException, Query, status

app = FastAPI()

# Danh sách sản phẩm mẫu
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(
    keyword: Optional[str] = Query(None, description="Tìm sản phẩm theo tên (không phân biệt hoa thường)"),
    max_price: Optional[float] = Query(None, description="Lọc sản phẩm có giá nhỏ hơn hoặc bằng giá này")
):
    # Xử lý bẫy dữ liệu: max_price không được âm
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="max_price không được âm"
        )
    
    filtered_products = products
    
    # Lọc theo keyword (không phân biệt chữ hoa, chữ thường)
    if keyword is not None and keyword.strip() != "":
        search_kw = keyword.strip().lower()
        filtered_products = [
            p for p in filtered_products if search_kw in p["name"].lower()
        ]
        
    # Lọc theo max_price
    if max_price is not None:
        filtered_products = [
            p for p in filtered_products if p["price"] <= max_price
        ]
        
    return filtered_products
```

---

## Phần 3: Kết quả Kiểm thử (Test Cases)

Bộ kiểm thử tự động `s3/test_main.py` xác minh:
- **`GET /products`** $\rightarrow$ Trả về đủ 4 sản phẩm. (ĐẠT)
- **`GET /products?keyword=mOuSe`** $\rightarrow$ Trả về đúng sản phẩm `"Mouse"`. (ĐẠT)
- **`GET /products?max_price=1000000`** $\rightarrow$ Trả về `"Mouse"` và `"Keyboard"`. (ĐẠT)
- **`GET /products?keyword=mouse&max_price=300000`** $\rightarrow$ Trả về `"Mouse"`. (ĐẠT)
- **`GET /products?max_price=-1`** $\rightarrow$ Trả về mã lỗi `400 Bad Request` cùng nội dung `{"detail": "max_price không được âm"}`. (ĐẠT)
