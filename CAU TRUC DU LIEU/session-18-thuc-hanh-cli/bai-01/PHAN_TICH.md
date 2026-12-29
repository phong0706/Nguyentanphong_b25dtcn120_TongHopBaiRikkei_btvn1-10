# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem kho** | Không có | `<vị trí>. <mã> | <tên>` (in từng sản phẩm từ vị trí 0) | Kho rỗng: không in sản phẩm |
| **2. Tra mã sản phẩm** | `code` (str) | `Tìm thấy <mã> | <tên> ở vị trí <i> (<k> lần xét)` | Không có: `Không có <mã> (<k> lần xét)` <br> Lỗi mã: `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số` |
| **3. Thêm sản phẩm** | `code` (str), `name` (str) | `Đã thêm <mã> ở vị trí <i>` | Lỗi mã: `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số` <br> Lỗi trùng: `Lỗi: Mã sản phẩm đã có: <mã>` <br> Lỗi tên: `Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự` |
| **4. Thoát** | Không có | `Kho có <n> sản phẩm. Tạm biệt!` | Kết thúc chương trình |

## 2. Luồng chương trình

Chương trình hoạt động theo vòng lặp `while True` trong `main.py`:
1. Hiển thị menu chính bằng hàm `show_menu()`.
2. Đọc lựa chọn từ bàn phím bằng `input("Chọn chức năng (1-4): ")`.
3. Nếu chọn **1**: Duyệt qua danh sách sản phẩm và in ra định dạng `<vị trí>. <mã> | <tên>`.
4. Nếu chọn **2**: 
   - Nhập mã sản phẩm cần tra.
   - Kiểm tra định dạng mã bằng `check_code(code)`. Nếu lỗi, bắt ngoại lệ `ValueError` và in `Lỗi: <thông báo>`.
   - Gọi `find_item(items, code)` để tìm kiếm nhị phân và in kết quả.
5. Nếu chọn **3**:
   - Nhập mã sản phẩm và tên sản phẩm.
   - Gọi `add_item(items, code, name)` thực hiện kiểm tra mã, kiểm tra tên, tìm vị trí chèn và thêm vào danh sách. Nếu có lỗi, bắt ngoại lệ và in `Lỗi: <thông báo>`.
   - In thông báo thành công `Đã thêm <mã> ở vị trí <i>`.
6. Nếu chọn **4**: In câu tạm biệt kèm số lượng sản phẩm và thoát vòng lặp (`break`).
7. Nếu lựa chọn khác (không nằm trong 1-4): In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và tiếp tục vòng lặp.

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

### Giải thuật tìm kiếm nhị phân (Đoạn đóng `[lo, hi]`)
1. Khởi tạo `lo = 0`, `hi = len(items) - 1`, `steps = 0`.
2. Vòng lặp `while lo <= hi`:
   - Tính `mid = (lo + hi) // 2`.
   - Tăng `steps += 1`.
   - So sánh mã cần tìm với `items[mid][0]`:
     - Nếu bằng nhau: Trả về `(mid, steps)`.
     - Nếu mã cần tìm nhỏ hơn `items[mid][0]`: Thu hẹp phạm vi tìm kiếm sang nửa trái bằng cách đặt `hi = mid - 1`.
     - Nếu mã cần tìm lớn hơn `items[mid][0]`: Thu hẹp phạm vi tìm kiếm sang nửa phải bằng cách đặt `lo = mid + 1`.
3. Nếu vòng lặp kết thúc mà không tìm thấy, trả về `(None, steps)`.

### Lưu đồ (Flowchart) ASCII
```text
      [Bắt đầu: find_item(items, code)]
                     │
                     ▼
             lo = 0, hi = len-1, steps = 0
                     │
                     ▼
             ┌───────────────┐
             │  lo <= hi ?   │◄──────────────┐
             └───────┬───────┘               │
               Không │ Có                    │
                     │                       │
                     ▼                       │
             mid = (lo + hi) // 2            │
             steps = steps + 1               │
                     │                       │
                     ▼                       │
            So sánh items[mid]               │
           ┌─────────┼─────────┐             │
      Bằng │   Nhỏ   │ Lớn     │             │
           │   hơn   │ hơn     │             │
           ▼         ▼         ▼             │
        Return   hi = mid-1  lo = mid+1      │
      (mid, steps)   │         │             │
                     └────┬────┘             │
                          │                  │
                          └──────────────────┘
                     │
               (Hết vòng lặp)
                     │
                     ▼
            Return (None, steps)
```

### Chạy tay với dữ liệu mẫu (`make_stock`)
Kho gồm 7 phần tử (vị trí từ 0 đến 6):
`[("PNJ1003", ...), ("PNJ1008", ...), ("PNJ1012", ...), ("PNJ1017", ...), ("PNJ1021", ...), ("PNJ1026", ...), ("PNJ1030", ...)]`

1. **Tra `PNJ1003` (mã đầu, vị trí 0):**
   - Lượt 1: `lo = 0, hi = 6` $\rightarrow$ `mid = 3` (`PNJ1017`). `PNJ1003 < PNJ1017` $\rightarrow$ `hi = 2`, `steps = 1`.
   - Lượt 2: `lo = 0, hi = 2` $\rightarrow$ `mid = 1` (`PNJ1008`). `PNJ1003 < PNJ1008` $\rightarrow$ `hi = 0`, `steps = 2`.
   - Lượt 3: `lo = 0, hi = 0` $\rightarrow$ `mid = 0` (`PNJ1003`). Khớp! Trả về `(0, 3)`.

2. **Tra `PNJ1030` (mã cuối, vị trí 6):**
   - Lượt 1: `lo = 0, hi = 6` $\rightarrow$ `mid = 3` (`PNJ1017`). `PNJ1030 > PNJ1017` $\rightarrow$ `lo = 4`, `steps = 1`.
   - Lượt 2: `lo = 4, hi = 6` $\rightarrow$ `mid = 5` (`PNJ1026`). `PNJ1030 > PNJ1026` $\rightarrow$ `lo = 6`, `steps = 2`.
   - Lượt 3: `lo = 6, hi = 6` $\rightarrow$ `mid = 6` (`PNJ1030`). Khớp! Trả về `(6, 3)`.

3. **Tra `PNJ1020` (không có, nằm giữa `PNJ1017` và `PNJ1021`):**
   - Lượt 1: `lo = 0, hi = 6` $\rightarrow$ `mid = 3` (`PNJ1017`). `PNJ1020 > PNJ1017` $\rightarrow$ `lo = 4`, `steps = 1`.
   - Lượt 2: `lo = 4, hi = 6` $\rightarrow$ `mid = 5` (`PNJ1026`). `PNJ1020 < PNJ1026` $\rightarrow$ `hi = 4`, `steps = 2`.
   - Lượt 3: `lo = 4, hi = 4` $\rightarrow$ `mid = 4` (`PNJ1021`). `PNJ1020 < PNJ1021` $\rightarrow$ `hi = 3`, `steps = 3`.
   - Vòng lặp dừng vì `lo (4) > hi (3)`. Trả về `(None, 3)`.

## 4. Vì sao `lo <= hi`; vì sao vòng lặp dừng

- **Vì sao dùng `lo <= hi` thay vì `lo < hi`:** Khi đoạn tìm kiếm chỉ còn đúng 1 phần tử (ví dụ `lo = hi = 0` như khi tìm `PNJ1003`, hoặc `lo = hi = 6` như khi tìm `PNJ1030`), nếu điều kiện là `lo < hi`, vòng lặp sẽ bị bỏ qua ngay lập tức và không xét phần tử duy nhất đó, dẫn đến báo "không có" (bẫy mã đầu và mã cuối). Sử dụng `lo <= hi` đảm bảo xét cả trường hợp `lo == hi`.
- **Vì sao vòng lặp luôn dừng:** Sau mỗi bước lặp, nếu không tìm thấy, khoảng tìm kiếm `[lo, hi]` luôn bị thu hẹp lại ít nhất 1 phần tử (do `lo = mid + 1` hoặc `hi = mid - 1`). Vì kích thước đoạn `hi - lo + 1` giảm dần và hữu hạn, vòng lặp chắc chắn sẽ kết thúc khi `lo > hi`.

## 5. Số lần xét nhiều nhất và Big-O

- **Số lần xét nhiều nhất với $n$ mã:** Trong tìm kiếm nhị phân, số lần xét tối đa là $\lfloor \log_2 n \rfloor + 1$. Với $9.000$ mã, $\lfloor \log_2 9000 \rfloor + 1 \approx 13 + 1 = 14$ lần xét (đáp ứng đúng yêu cầu bẫy giờ cao điểm tối đa 14 lần xét).
- **Độ phức tạp thuật toán (Big-O):**
  - **Tra cứu (`find_item`):** $O(\log n)$ thời gian, $O(1)$ bộ nhớ.
  - **Tìm vị trí chèn (`insert_position`):** $O(\log n)$ thời gian sử dụng tìm kiếm nhị phân, $O(1)$ bộ nhớ.
  - **Thêm sản phẩm (`add_item`):** $O(n)$ thời gian do cần dịch chuyển các phần tử trong danh sách khi chèn bằng phương thức `.insert()`, $O(1)$ bộ nhớ phụ trợ.