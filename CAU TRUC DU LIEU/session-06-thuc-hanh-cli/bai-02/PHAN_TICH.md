# Phân tích và thiết kế: CGV Seat Map CLI

## 1. Cách biểu diễn phòng chiếu

Phòng chiếu là một list hai chiều `hall`. Mỗi phần tử `hall[r]` là một hàng ghế (hàng A ở `r = 0`, hàng B ở `r = 1`, ...). Mỗi ô trong hàng là `"."` (trống) hoặc `"X"` (đã đặt).

Truy cập ghế theo chỉ số: `hall[hàng][cột]`.

### Vì sao `[["."] * 3] * 2` là sai

Phép nhân list chỉ sao chép **tham chiếu**, không sao chép nội dung. Cụ thể:

```
r = ["."] * 3            # r là một list
hall = [r] * 2          # hall chứa hai tham chiếu cùng trỏ tới r
```

Sơ đồ bộ nhớ:

```
hall ──► [ ref ]──┐
          [ ref ]──┤──► r ──► [ ".", ".", "." ]
```

Hai hàng là cùng một đối tượng. Kiểm chứng:

```python
hall = [["."] * 3] * 2
hall[0] is hall[1]        # True
hall[0][0] = "X"          # đặt A1 ...
hall                      # [["X", ".", "."], ["X", ".", "."]]  -> B1 cũng bị đổi
```

### Cách tạo đúng

```python
hall = [["."] * 3 for _ in range(2)]
```

Sơ đồ bộ nhớ:

```
hall ──► [ ref ]──► [ ".", ".", "." ]   (list riêng cho hàng A)
         [ ref ]──► [ ".", ".", "." ]   (list riêng cho hàng B)
```

Kiểm chứng:

```python
hall = [["."] * 3 for _ in range(2)]
hall[0] is hall[1]        # False
hall[0][0] = "X"
hall                      # [["X", ".", "."], [".", ".", "."]]  -> B1 không đổi
```

Trong `ghe_cgv.py`, hàm `make_hall` dùng cách tạo đúng này.

## 2. Đổi tên ghế thành chỉ số

Công thức, với tên ghế gồm một chữ cái hàng và một số ghế (bắt đầu từ 1):

- Chỉ số hàng: `hang = ord(ký_tự_hàng) - ord('A')`
- Chỉ số cột: `cot = số_ghế - 1`

Ví dụ `C5`: `hang = ord('C') - ord('A') = 2`, `cot = 5 - 1 = 4`, nên truy cập `hall[2][4]`.

Các điều kiện hợp lệ:
- Sau khi `strip()` và `upper()`, độ dài tối thiểu là 2, ký tự đầu là chữ, phần còn lại là số.
- `0 <= hang < so_hang` và `1 <= so_ghe <= so_ghe_moi_hang`.

## 3. Thiết kế từng chức năng

### Chức năng 1: Xem sơ đồ ghế

- **Input:** `hall`
- **Output:** chuỗi sơ đồ từ `render(hall)`, và dòng `Còn trống <a>/<n> ghế`.
- **Thường:** in sơ đồ, `free_count(hall)` trả về số ghế trống.
- **Bẫy:** không có lỗi nhập liệu. Cần kiểm tra `free_count` đúng sau khi đặt hoặc hủy (bẫy 1).

### Chức năng 2: Đặt ghế

- **Input:** `hall`, tên ghế (chuỗi).
- **Output:** ghế được đánh dấu `"X"`, thông báo `Đã đặt ghế C5.`
- **Thường:** tên hợp lệ và ghế đang trống.
- **Bẫy 2:** tên sai (`5B`, `CC5`, chuỗi rỗng) gây `ValueError("Lỗi: Ghế không hợp lệ")`; ngoài phòng (`F1`, `A11`, `A0`) gây `ValueError("Lỗi: Ghế ngoài phòng chiếu")`.
- **Bẫy 3:** ghế đã có `"X"` gây `ValueError("Lỗi: Ghế <ghế> đã có người đặt")`.
- **Bẫy 1:** chỉ thay đổi đúng ô `hall[hang][cot]`, không ảnh hưởng hàng khác.

### Chức năng 3: Hủy ghế

- **Input:** `hall`, tên ghế.
- **Output:** ghế được đặt lại `"."`, thông báo `Đã hủy ghế C5.`
- **Thường:** ghế đang là `"X"`.
- **Bẫy 2, 3:** tương tự đặt ghế; ghế đang trống gây `Lỗi: Ghế <ghế> chưa được đặt`.

### Chức năng 4: Tìm ghế ngồi cùng nhau

- **Input:** `hall`, số người `k` (nguyên từ 1 đến 10).
- **Output:** tuple `(ghế đầu, ghế cuối)` hoặc `None`. Menu in `Gợi ý: <đầu> đến <cuối>` hoặc `Không còn đủ ghế liền nhau.`
- **Luồng:**
  1. Duyệt hàng từ A đến hết, mỗi hàng duyệt từ trái sang phải một lượt.
  2. Đếm số ô `"."` liên tiếp `dem`. Gặp `"X"` thì đặt `dem = 0`.
  3. Khi `dem == k` tại cột `c`, khối kết thúc ở `c`. Ghế cuối là `c + 1` (số ghế, 1-based). Ghế đầu là `c - k + 2`.
  4. Nếu không tìm thấy khối nào thì trả về `None`.
- **Bẫy 4:**
  - Khối đúng bằng cả hàng (10 người, hàng B): `dem` đạt 10 tại cột cuối, trả về `B1 đến B10`.
  - Khối nằm cuối hàng: vòng lặp vẫn kiểm tra đến cột cuối, không bỏ sót.
  - Không đủ ghế: trả về `None`, menu in `Không còn đủ ghế liền nhau.`
- **Bẫy 5:** `k` ngoài 1 đến 10 hoặc không phải số thì `main` in `Lỗi: Số người phải là số nguyên từ 1 đến 10` và không gọi `find_block`.

### Chức năng 5: Thoát

- **Input:** lựa chọn `5`.
- **Output:** `Tạm biệt!`, kết thúc vòng lặp.
- **Bẫy 5:** lựa chọn khác 1 đến 5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu.

## 4. Luồng chương trình

```
khởi tạo hall = make_sample_hall()
lặp:
    in menu, đọc lựa chọn
    nếu 1: in render(hall), in "Còn trống ..."
    nếu 2: đọc tên ghế, thử book(); thành công in "Đã đặt", lỗi in thông báo
    nếu 3: đọc tên ghế, thử cancel(); thành công in "Đã hủy", lỗi in thông báo
    nếu 4: đọc k, kiểm tra 1..10, gọi find_block(), in gợi ý hoặc thông báo
    nếu 5: in "Tạm biệt!", thoát
    khác: in lỗi lựa chọn
```

Nguyên tắc: hàm nghiệp vụ không gọi `input()` hay `print()`, chỉ báo lỗi bằng `ValueError`. `main` bắt lỗi và in thông báo, nên chương trình không dừng khi nhập sai.

## 5. Độ phức tạp

Gọi `R` là số hàng, `C` là số ghế mỗi hàng.

| Thao tác | Big-O | Lý do |
|---|---|---|
| Đổi tên ghế (`parse_seat`) | O(1) | Chỉ xử lý vài ký tự |
| Đặt / hủy ghế | O(1) | Truy cập trực tiếp `hall[hang][cot]` sau khi đổi tên |
| Đếm ghế trống (`free_count`) | O(R × C) | Phải duyệt toàn bộ ô |
| Tìm khối k ghế (`find_block`) | O(R × C) | Mỗi ô được xét đúng một lần |

Lưu ý: `row.count(".")` trong `free_count` cũng duyệt một hàng theo thời gian O(C), nên tổng vẫn là O(R × C).

## 6. Kiểm chứng với dữ liệu mẫu

Dữ liệu mẫu: phòng 5 hàng × 10 ghế, đã đặt `A3, A4, C5, C6, C7, E1`.

- Tổng ghế: 50. Ghế đã đặt: 6. Còn trống: 44. Khớp với `Còn trống 44/50 ghế`.
- Tìm 3 ghế liền nhau: hàng A có `A3, A4` đã đặt, nên khối đầu tiên là `A5 đến A7`. Khớp với màn hình mẫu.