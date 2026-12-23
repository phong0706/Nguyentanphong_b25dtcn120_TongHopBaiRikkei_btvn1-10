# Phân tích và thiết kế: Bách Hóa Xanh Price Board CLI

## 1. Input / Output

| Chức năng | Input | Output trường hợp thường | Trường hợp bẫy |
|---|---|---|---|
| 1. Xem bảng | không | Bảng giá tăng dần | Cùng giá: xếp theo tên. List gốc không đổi |
| 2. Thêm | tên, giá | `Đã thêm <tên>`, thêm vào cuối list | Tên rỗng; tên đã có (kể cả khác hoa thường, thừa khoảng trắng); giá sai. List không đổi |
| 3. Đổi giá | tên, giá mới | `Đã đổi giá <tên>` | Tên rỗng; không có mặt hàng; giá sai. List không đổi |
| 4. k món rẻ nhất | k | k dòng đầu của bảng đã xếp | k không phải số nguyên từ 1 đến n |
| 5. Thoát | không | Số mặt hàng | |

Thứ tự kiểm tra: tên trước, giá sau. Chỉ sửa list khi mọi dữ liệu đã hợp lệ.

**Các bẫy**

| Bẫy | Input ví dụ | Output / cách xử lý |
|---|---|---|
| 1. Tên khác kiểu | thêm `hành lá` | `Lỗi: Mặt hàng đã có: hành lá` |
| 2. Giá sai | `800`, `500001`, `1.5`, `-5`, `abc`, rỗng | `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 3. Cùng giá | ba món 20000 | Luôn xếp theo tên |
| 4. List gốc | xem bảng | List gốc giữ thứ tự nhập hàng |
| 5. 2.000 mặt hàng | xem bảng | Khoảng 2 triệu phép so sánh, khóa so sánh tính một lần |

## 2. Luồng chương trình

    items = make_items()
    lặp:
        in menu, đọc lựa chọn
        1: in sorted_board(items)
        2: đọc tên, giá; add_item
        3: đọc tên, giá; change_price
        4: đọc k; in cheapest(items, k)
        5: in số mặt hàng, dừng
        khác: báo lỗi
        gặp ValueError: in "Lỗi: ..." rồi quay lại menu

## 3. Selection sort

- B1: Chép từng cặp `[tên, giá]` sang `board`, đặt `i = 0`.
- B2: Nếu `i >= n - 1` thì dừng.
- B3: Đặt `min_index = i`.
- B4: Duyệt `j` từ `i + 1` đến `n - 1`. Nếu `(giá, tên)` tại `j` nhỏ hơn tại `min_index` thì `min_index = j`.
- B5: Nếu `min_index != i` thì đổi chỗ hai phần tử.
- B6: Tăng `i`, quay lại B2.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chép từng cặp vào board; i = 0]
    B --> C{i < n - 1?}
    C -- Không --> Z([Trả về board])
    C -- Có --> D[min_index = i; j = i + 1]
    D --> E{j < n?}
    E -- Có --> F{khóa j < khóa min_index?}
    F -- Có --> G[min_index = j]
    F -- Không --> H[j = j + 1]
    G --> H
    H --> E
    E -- Không --> I{min_index khác i?}
    I -- Có --> J[Đổi chỗ i và min_index]
    I -- Không --> K[i = i + 1]
    J --> K
    K --> C
```

### Chạy tay trên 5 mặt hàng mẫu (giá tính bằng nghìn đồng)

| Lượt | Món nhỏ nhất phần chưa xếp | List sau lượt | So sánh |
|---|---|---|---|
| Đầu | | Cà chua 25, Hành lá 8, Khoai tây 32, Cải ngọt 18, Cà rốt 22 | |
| 1 | Hành lá | Hành lá 8, Cà chua 25, Khoai tây 32, Cải ngọt 18, Cà rốt 22 | 4 |
| 2 | Cải ngọt | Hành lá 8, Cải ngọt 18, Khoai tây 32, Cà chua 25, Cà rốt 22 | 3 |
| 3 | Cà rốt | Hành lá 8, Cải ngọt 18, Cà rốt 22, Cà chua 25, Khoai tây 32 | 2 |
| 4 | Cà chua (không đổi chỗ) | Hành lá 8, Cải ngọt 18, Cà rốt 22, Cà chua 25, Khoai tây 32 | 1 |

## 4. Số phép so sánh

Với n mặt hàng: (n-1) + (n-2) + ... + 1 = n(n-1)/2, tức O(n²). Với n = 5 là 10, với n = 2000 là 1.999.000.

Bảng gần xếp xong vẫn tốn như vậy, vì muốn chắc một phần tử là nhỏ nhất thì phải xét hết phần chưa xếp. Thuật toán không có điều kiện dừng sớm. Chỉ số lần đổi chỗ thay đổi (tối đa n - 1).

## 5. Vì sao chép từng cặp

`list(items)` chỉ tạo list ngoài mới, các cặp `[tên, giá]` bên trong vẫn dùng chung. Khi đó đổi giá trong list gốc sẽ làm bảng đã lấy trước đó đổi theo: giá mới nằm ở vị trí cũ, bảng không còn đúng thứ tự. Chép từng cặp giúp bảng là bản chụp độc lập.