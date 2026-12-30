# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự | không | `1. VJ1004 \| Hỗ trợ đặc biệt \| ghế 18B`, ... | Danh sách trống: `Không còn khách chờ`. Danh sách check-in không đổi |
| 2. Check-in | mã vé, nhóm, ghế (chuỗi) | `Đã check-in <mã>`, lưu dạng chuẩn | Mã sai dạng; khách đã check-in; nhóm sai; ghế sai; ghế đã có người |
| 3. Mời lên máy bay | k (chuỗi, đổi sang số nguyên) | `Mời lên máy bay: <mã>, <mã>`, xóa khỏi danh sách chờ | `0`, quá số khách, chữ: `Số khách phải từ 1 đến <n>`. Trống: `Không còn khách chờ` |
| 4. Thoát | không | `Còn <n> khách chờ. Tạm biệt!` | |
| Menu | lựa chọn | | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

    passengers = make_passengers()
    lặp:
        in menu, đọc lựa chọn
        1: in boarding_order(passengers)
        2: đọc mã, nhóm, ghế; check_in
        3: nếu còn khách: đọc k; board
        4: in số khách còn lại, dừng
        khác: báo lựa chọn không hợp lệ
        gặp ValueError: in "Lỗi: ..." rồi quay lại menu

Thứ tự kiểm tra khi check-in: mã vé, trùng mã, nhóm, ghế, trùng ghế.

## 3. Khóa so sánh ba tiêu chí

Khóa là tuple `(hạng nhóm, -hàng, chữ ghế)`. Python so tuple lần lượt từ trái sang phải.

- Hạng nhóm: Hỗ trợ đặc biệt 0, SkyBoss 1, Thường 2 (tăng dần).
- Hàng cần giảm dần, nên đổi dấu: 31 thành -31, nhỏ hơn -12 nên đứng trước.
- Chữ ghế tăng dần: A đứng trước F.

Ví dụ: 31A là `(2, -31, "A")`, 31F là `(2, -31, "F")`, 12C là `(2, -12, "C")`.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

- B1: Chép danh sách sang `order`, đặt `i = 1`.
- B2: Nếu `i >= n` thì dừng.
- B3: `current = order[i]`, `j = i - 1`.
- B4: Khi `j >= 0` và khóa `order[j]` lớn hơn khóa `current`: dời `order[j]` sang `j + 1`, giảm `j`.
- B5: Đặt `current` vào `j + 1`.
- B6: Tăng `i`, quay lại B2.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chép sang order; i = 1]
    B --> C{i < n?}
    C -- Không --> Z([Trả về order])
    C -- Có --> D[current = order i; j = i - 1]
    D --> E{j >= 0 và khóa order j > khóa current?}
    E -- Có --> F[order j+1 = order j; j = j - 1]
    F --> E
    E -- Không --> G[order j+1 = current; i = i + 1]
    G --> C
```

### Chạy tay trên 6 khách mẫu (ghi 4 số cuối của mã vé)

Ban đầu: 1001 (Thường 12C), 1002 (SkyBoss 2A), 1003 (Thường 31F), 1004 (Hỗ trợ 18B), 1005 (Thường 31A), 1006 (SkyBoss 1C).

| i | Chèn | Danh sách sau lượt | So sánh | Dời |
|---|---|---|---|---|
| 1 | 1002 | 1002, 1001, 1003, 1004, 1005, 1006 | 1 | 1 |
| 2 | 1003 | 1002, 1003, 1001, 1004, 1005, 1006 | 2 | 1 |
| 3 | 1004 | 1004, 1002, 1003, 1001, 1005, 1006 | 3 | 3 |
| 4 | 1005 | 1004, 1002, 1005, 1003, 1001, 1006 | 3 | 2 |
| 5 | 1006 | 1004, 1002, 1006, 1005, 1003, 1001 | 4 | 3 |

Tổng: 13 phép so sánh, 10 lần dời.

Danh sách gần như đã xếp thì vòng `while` dừng sớm, nên số phép so sánh gần n - 1, tức O(n). Trường hợp xấu nhất (xếp ngược) là n(n-1)/2, tức O(n²).