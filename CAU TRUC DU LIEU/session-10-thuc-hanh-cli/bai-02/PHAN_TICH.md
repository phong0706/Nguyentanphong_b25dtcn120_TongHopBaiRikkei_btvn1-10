# Phân tích và thiết kế: Mobifone Call Queue CLI

## 1. Input/Output từng chức năng

| Chức năng | Input | Output (trường hợp thường) | Bẫy và kết quả |
|---|---|---|---|
| 1. Xem hàng chờ | không | Liệt kê `i. CGxxx \| số` từ đầu đến cuối, rồi `Đang chờ: n cuộc gọi` | Hàng trống: `Hàng chờ trống.` và `Đang chờ: 0 cuộc gọi` |
| 2. Có cuộc gọi đến | số điện thoại | `Đã xếp CGxxx (số), vị trí n.` (n là số cuộc gọi đang chờ sau khi xếp) | Sai định dạng: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Đang chờ: `Lỗi: Số xxx đang trong hàng chờ` |
| 3. Nhận cuộc gọi | không | `Đang nghe CGxxx (số).` (cuộc gọi đầu hàng, được lấy ra) | Hàng trống: `Lỗi: Không có cuộc gọi đang chờ` |
| 4. Xem cuộc gọi tiếp theo | không | `Tiếp theo: CGxxx (số)` (không lấy ra) | Hàng trống: `Không có cuộc gọi đang chờ.` |
| 5. Thoát | không | `Tổng đài kết thúc ca trực. Tạm biệt!` và dừng | Không có |

Lựa chọn menu ngoài 1 đến 5 thì in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hiện lại menu.

Số điện thoại được cắt khoảng trắng hai đầu trước khi kiểm tra. Kiểm tra theo thứ tự: (a) đúng 10 chữ số, bắt đầu bằng 0; (b) số chưa có trong hàng chờ. Mã cuộc gọi tăng theo bộ đếm `issued`, không theo kích thước hàng, nên số đã được nghe rồi gọi lại vẫn nhận mã mới (CG005).

## 2. Luồng chương trình

```
khởi tạo q = make_queue()  (3 cuộc gọi, issued = 3)
lặp:
    in menu, đọc lựa chọn
    nếu 1: duyệt q từ head, in từng cuộc gọi, in số lượng
    nếu 2: đọc số
           thử: incoming(q, số) -> in "Đã xếp ..., vị trí size"
           lỗi ValueError: in "Lỗi: ..."
    nếu 3: thử: answer(q) -> in "Đang nghe ..."
           lỗi ValueError: in "Lỗi: ..."
    nếu 4: nếu rỗng in "Không có ..."; ngược lại in peek()
    nếu 5: in lời tạm biệt, thoát
    khác: in thông báo lựa chọn không hợp lệ
```

Hàm nghiệp vụ (`incoming`, `answer`) không gọi `input()` hay `print()`. Mọi thông báo lỗi nằm ở `main.py` và mọi lỗi nghiệp vụ được đẩy lên dưới dạng `ValueError`, nên chương trình không dừng.

## 3. Diễn biến head và tail

Ký hiệu `[CG, số]` là một nút. `None` là giá trị rỗng.

Trạng thái ban đầu sau `make_queue()`:

```
head -> [CG001] -> [CG002] -> [CG003] <- tail
```

Nhận CG001 (`answer`): head chuyển sang nút kế tiếp, tail không đổi.
```
head -> [CG002] -> [CG003] <- tail
```

Nhận CG002, CG003, CG004 đến hết (nhận hết hàng):
```
Sau khi nhận CG003 (nút cuối cùng):  head -> None,  tail -> None,  size = 0
```

Có cuộc gọi mới (CG005): hàng rỗng nên nút mới vừa là head vừa là tail.
```
head -> [CG005] <- tail      (head is tail, size = 1)
```
Đây là bẫy 1. Nếu không đưa `tail` về `None` khi hàng rỗng, `tail` vẫn trỏ vào nút đã bị bỏ và `enqueue` sẽ gắn nút mới vào một nút đã rời khỏi hàng, cuộc gọi biến mất.

Nếu hàng đang có phần tử, `enqueue` gắn nút mới vào sau `tail` rồi cập nhật `tail`:
```
head -> [CG002] -> [CG003] -> [CG004] <- tail
```

## 4. Vì sao cần cả head và tail

- `head` cho biết cuộc gọi kế tiếp để nhận (`dequeue`, `peek`) trong O(1).
- `tail` cho biết chỗ nối cuộc gọi mới (`enqueue`) trong O(1). Nếu chỉ có `head`, mỗi lần thêm phải duyệt từ đầu đến cuối để tìm nút cuối, tức O(n).

## 5. Big-O

| Phương thức | Thời gian | Ghi chú |
|---|---|---|
| `enqueue` | O(1) | Gắn vào `tail` |
| `dequeue` | O(1) | Lấy `head` |
| `peek` | O(1) | Đọc `head`, không đổi trạng thái |
| `is_empty` | O(1) | Kiểm tra `head is None` |
| `size` | O(1) | Đọc `_size` |
| Kiểm tra số đang chờ (`_dang_cho`) | O(n) | Duyệt cả hàng để tìm số trùng |
| Xem hàng chờ (`show_queue`) | O(n) | Phải in từng cuộc gọi |

Kiểm tra số trùng là O(n) vì hàng liên kết không có chỉ mục để tra nhanh. Với tổng đài, n là số cuộc gọi đang chờ, thường nhỏ hơn nhiều so với số cuộc gọi cả ngày, nên O(n) ở đây chấp nhận được. Nếu cần nhanh hơn, có thể thêm một tập hợp (set) các số đang chờ, đổi lại phải giữ tập hợp đồng bộ khi xếp và nhận cuộc gọi.

## 6. Vì sao list.pop(0) không phù hợp

`list.pop(0)` phải dịch chuyển mọi phần tử còn lại lên một vị trí, nên tốn O(n) cho mỗi lần nhận cuộc gọi. Khi hàng chờ dài, mỗi lần nhận đều chậm hơn, đúng với triệu chứng đề bài mô tả. Hàng đợi liên kết với `head` và `tail` loại bỏ việc dịch chuyển này: nhận và xếp đều O(1), không phụ thuộc độ dài hàng.