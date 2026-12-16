# VnExpress Back Forward CLI – Phân tích và thiết kế

## 1. Mô hình dữ liệu

| Thành phần | Kiểu | Ý nghĩa |
|---|---|---|
| `current` | `str` | Mã bài đang đọc. Khởi tạo `A100` (trang chủ). |
| `back` | `deque(maxlen=5)` | Các bài đã đọc trước đó. Phần tử **phải** (`right`) là bài gần nhất. Khi đủ 5 bài, `append` tự bỏ phần tử **trái** (bài cũ nhất). |
| `forward` | `list` (ngăn xếp) | Các bài vừa rời đi bằng Quay lại. Phần tử **cuối** là bài sẽ tới trước. |

Quy ước vẽ: `back` viết từ cũ đến mới, `[A100, A201]` nghĩa là A201 là bài gần nhất (sẽ được lấy khi Quay lại). `forward` viết từ đáy đến đỉnh, `[A203, A202]` nghĩa là A202 sẽ được tới trước.

Bất biến: `len(back) ≤ 5`, và `len(back) + len(forward) ≤ 5` (xem mục 5).

## 2. Input/Output từng chức năng

Quy ước: hàm nghiệp vụ trả về `(thành_công, thông_báo)`; chỉ `main.py` mới gọi `input()` và `print()`.

### Chức năng 1 – Xem bài đang đọc
- **Input:** không có.
- **Output:** `Đang đọc: <current>`. Không đổi trạng thái.

### Chức năng 2 – Mở bài
- **Input:** chuỗi mã bài.
- **Luồng thường:** chuẩn hóa mã (bỏ khoảng trắng, viết hoa) → `current` đẩy vào `back` → `current` = mã mới → xóa sạch `forward` → `Đang đọc: <mã>`.
- **Bẫy 1:** mở bài mới khi `forward` không rỗng → `forward` bị xóa sạch, vì lịch sử tiến tới không còn đúng sau khi rẽ nhánh.
- **Bẫy 2:** `back` đã đủ 5 → `append` tự bỏ bài cũ nhất; bài đang đọc không bao giờ nằm trong `back` lúc bị bỏ nên không mất.
- **Bẫy 5:** mã sai dạng → `Lỗi: Mã bài không hợp lệ`; mã trùng `current` (kể cả gõ thường) → `Lỗi: Bạn đang đọc bài <mã>`. Cả hai trường hợp không đổi trạng thái.

### Chức năng 3 – Quay lại
- **Luồng thường:** `current` vào `forward` → `current` = `back.pop()` (phải nhất) → `Đang đọc: <mã>`.
- **Bẫy 3:** lấy bài gần nhất trước vì `pop()` từ đầu phải.
- **Bẫy 5:** `back` rỗng → `Lỗi: Không có bài để quay lại`, không đổi trạng thái.

### Chức năng 4 – Tiến tới
- **Luồng thường:** `current` vào `back` → `current` = `forward.pop()` (phần tử cuối) → `Đang đọc: <mã>`.
- **Bẫy 3:** bài vừa rời đi bằng Quay lại nằm ở đỉnh `forward`, nên được lấy trước.
- **Bẫy 5:** `forward` rỗng → `Lỗi: Không có bài để tiến tới`.

### Chức năng 5 – Xem lịch sử (menu phụ)
- **Input:** lựa chọn 1 (quay lại được), 2 (tiến tới được), 3 (về menu chính).
- **Output:** danh sách mã, sắp theo thứ tự bài sẽ tới trước đứng trước (đảo `back` và đảo `forward`). Rỗng thì in `(trống)`.
- **Bẫy 4:** chỉ đọc, dùng `list(reversed(...))` trên bản sao, không `pop`, không `clear`.

### Chức năng 6 – Thoát
- In `Tạm biệt!`, kết thúc vòng lặp.

### Luồng chương trình (mã giả)

```
khởi tạo doc = Reader()
lặp:
    in MENU_CHINH
    lc = nhập("Chọn chức năng (1-6): ")
    nếu hết dữ liệu: thoát
    nếu lc = 1: in xem_bai_dang_doc()
    nếu lc = 2: ma = nhập("Mã bài: "); in mo_bai(ma)
    nếu lc = 3: in quay_lai()
    nếu lc = 4: in tien_toi()
    nếu lc = 5: lặp menu phụ (1 quay lại được, 2 tiến tới được, 3 về menu chính)
    nếu lc = 6: in "Tạm biệt!"; thoát
    ngược lại: in "Lỗi: Lựa chọn không hợp lệ"
```

Không chức năng nào dừng chương trình khi gặp lỗi; lỗi chỉ được in ra và vòng lặp tiếp tục.

## 3. Vẽ trạng thái theo màn hình mẫu

Khởi tạo: `current = A100`, `back = deque([], maxlen=5)`, `forward = []`.

| Bước | Thao tác | current | back | forward | Thông báo |
|---|---|---|---|---|---|
| 0 | Khởi tạo | A100 | [] | [] | – |
| 1 | 3 Quay lại | A100 | [] | [] | `Lỗi: Không có bài để quay lại` |
| 2 | 2 Mở `a201` | A201 | [A100] | [] | `Đang đọc: A201` |
| 3 | 2 Mở `A202` | A202 | [A100, A201] | [] | `Đang đọc: A202` |
| 4 | 2 Mở `A202` | A202 | [A100, A201] | [] | `Lỗi: Bạn đang đọc bài A202` |

Các thao tác thêm để minh họa Quay lại và Tiến tới (không có trong màn hình mẫu):

| Bước | Thao tác | current | back | forward | Thông báo |
|---|---|---|---|---|---|
| 5 | 3 Quay lại | A201 | [A100] | [A202] | `Đang đọc: A201` |
| 6 | 4 Tiến tới | A202 | [A100, A201] | [] | `Đang đọc: A202` |
| 7 | 3 Quay lại, rồi 2 Mở `A300` | A300 | [A100, A201] | [] | `Đang đọc: A300` (forward đã bị xóa) |

## 4. Vì sao không xóa phần tử đầu list mỗi lần đầy

Cách cũ: khi đủ 5 bài thì `list.pop(0)` hoặc `del list[0]`.

- **Chậm:** `pop(0)` phải dịch toàn bộ phần tử còn lại lên một vị trí, tốn O(n). Với n = 5 thì không đáng kể, nhưng cách làm này sai về độ phức tạp, và sẽ thành vấn đề khi mở rộng.
- **Dễ sai:** list có hai đầu được dùng cho hai việc khác nhau (đầu cũ bị bỏ, đầu mới được thêm vào). Nếu thứ tự thao tác bị đảo, ví dụ thêm `current` vào trước rồi mới xóa đầu, hoặc xóa theo chỉ số tính sai độ dài, thì bài vừa đọc có thể bị xóa nhầm. Đó chính là lỗi của bản cũ.
- **Khai báo rõ ràng hơn:** `deque(maxlen=5)` đưa quy tắc "giữ tối đa 5 bài gần nhất" vào cấu trúc dữ liệu. Không cần viết logic cắt tỉa thủ công.

`deque(maxlen=5)` khi `append` lúc đã đủ 5 phần tử: phần tử ở đầu trái bị loại bỏ, phần tử mới được thêm vào đầu phải, và việc này diễn ra trong một thao tác nguyên tử. Vì `current` không nằm trong `back` tại thời điểm `append`, bài đang đọc không thể bị loại.

Khi Tiến tới làm `back` đầy, bài cũ nhất cũng bị loại theo cùng quy tắc, đúng với yêu cầu chỉ nhớ 5 bài để quay lại.

## 5. Độ phức tạp

| Thao tác | Cấu trúc | Big-O |
|---|---|---|
| `back.append` (kể cả khi đầy, tự loại đầu trái) | deque | O(1) |
| `back.pop()` (phần tử phải) | deque | O(1) |
| `forward.append`, `forward.pop()` (cuối list) | list | O(1) trung bình (amortized) |
| `forward.clear()` | list | O(k), k ≤ 5 |
| `check_code` | chuỗi 4 ký tự | O(1) |
| `mo_bai`, `quay_lai`, `tien_toi`, `xem_bai_dang_doc` | tổng hợp | O(1) |
| `xem_lich_su` | đảo 2 danh sách | O(k), k ≤ 5 |
| So sánh cách cũ `list.pop(0)` khi đầy | list | O(n), dịch chuyển phần tử |

Bất biến `len(back) + len(forward) ≤ 5`: `mo_bai` chuyển một bài vào `back` và xóa `forward`; `quay_lai` và `tien_toi` chỉ chuyển giữa hai ngăn, và `tien_toi` còn có thể làm rơi bài cũ nhất của `back`. Tổng không bao giờ tăng quá 5, nên ngăn `forward` cũng bị chặn ở 5.

## 6. Kiểm thử

- Chạy lại kịch bản mẫu: đầu ra khớp từng dòng.
- Kiểm thử 5 bẫy: mở bài sau Quay lại xóa forward; đủ 5 bài thì bài cũ nhất rơi và bài đang đọc được giữ; thứ tự Quay lại và Tiến tới; Xem lịch sử không đổi trạng thái; nhập sai không đổi trạng thái.
- Kiểm thử ngẫu nhiên 5000 thao tác: bất biến `len(back) ≤ 5` và `len(back) + len(forward) ≤ 5` luôn đúng.