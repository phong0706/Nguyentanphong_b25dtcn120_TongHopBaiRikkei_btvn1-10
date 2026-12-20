# Lỗi chèn món mới vào bảng Flash Sale của Lazada

### 1. Bối cảnh nghiệp vụ

![Món rẻ nhất sàn bị kẹt ở vị trí thứ hai, còn ô tô sáng luôn lệch một ô.](minh_hoa.png)

*Món rẻ nhất sàn bị kẹt ở vị trí thứ hai, còn ô tô sáng luôn lệch một ô.*

Bạn là kỹ sư phần mềm trong nhóm khuyến mãi của Lazada.

Trong giờ **Flash Sale**, bảng giá các món đang giảm giá luôn được giữ tăng dần. Mỗi khi một shop đăng thêm một món, hệ thống không xếp lại cả bảng mà chỉ **chèn** món mới vào đúng chỗ: đây chính là **một lượt** của Insertion sort (Lesson 03). Giao diện dùng vị trí trả về để tô sáng món mới trong vài giây.

Hàm `insert_sorted(board, price)` theo đặc tả:

- `board` là list giá (nghìn đồng) **đã xếp tăng dần**, có thể rỗng. Hàm thêm `price` vào đúng chỗ, **tại chỗ**, để `board` vẫn tăng dần.
- **Món mới đứng sau mọi món cùng giá đã có**: shop đăng trước được hiện trước. Nghĩa là chỉ dịch các món **đắt hơn** món mới.
- Trả về **vị trí** (chỉ số) của món mới trong `board` sau khi chèn.
- Giải thuật: thêm tạm món mới vào cuối; đi từ phần tử cuối của phần đã xếp sang trái, phần tử nào lớn hơn giá mới thì dịch sang phải một ô; gặp phần tử không lớn hơn **hoặc đi hết list** thì dừng; đặt giá mới vào ô trống.

Kịch bản kiểm tra (đoạn cuối tệp): bảng `[49, 79, 99, 99, 149]`; lần lượt thêm 89, 99 (trùng giá đã có), 29 (rẻ nhất, phải lên đầu), 199 (đắt nhất); cuối cùng thêm một món vào bảng trống.

Kết quả đúng cần hiển thị:

```plaintext
Thêm  89 -> vị trí 2: [49, 79, 89, 99, 99, 149]
Thêm  99 -> vị trí 5: [49, 79, 89, 99, 99, 99, 149]
Thêm  29 -> vị trí 0: [29, 49, 79, 89, 99, 99, 99, 149]
Thêm 199 -> vị trí 8: [29, 49, 79, 89, 99, 99, 99, 149, 199]
Bảng trống, thêm 59 -> vị trí 0 [59]
```

### 2. Vấn đề hiện tại

Bộ phận khuyến mãi và chủ shop phản ánh:

- Món mới rẻ nhất sàn (29 nghìn) lại hiện ở vị trí thứ hai, sau món 49 nghìn.
- Ô được tô sáng luôn là ô ngay **trước** món vừa đăng.
- Shop đăng sau một món cùng giá lại được hiện trước shop đăng sớm hơn, nhiều shop khiếu nại.
- Thêm món vào bảng trống thì giao diện tô sáng ô số −1, một ô không tồn tại.

Nhắc lại kiến thức (Lesson 03):

- Vòng dịch có hai lối ra: gặp phần tử không lớn hơn giá trị đang chèn, hoặc đã đi qua ô 0. Điều kiện phải cho phép xét ô 0.
- Khi vòng dịch dừng ở `j`, ô trống là `j + 1`.
- Điều kiện dịch quyết định món cùng giá đứng trước hay sau: `>` chỉ dịch món đắt hơn, `>=` dịch cả món cùng giá.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `flash_sale.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def insert_sorted(board, price):
    # Chèn price vào list board đã xếp tăng dần (một lượt của Insertion sort).
    # Quy tắc: món mới đứng SAU các món cùng giá đã có. Trả về vị trí đã chèn để giao diện tô sáng.
    board.append(price)
    j = len(board) - 2
    while j > 0 and board[j] >= price:
        board[j + 1] = board[j]
        j -= 1
    board[j + 1] = price
    return j


if __name__ == "__main__":
    board = [49, 79, 99, 99, 149]
    for price in (89, 99, 29, 199):
        pos = insert_sorted(board, price)
        print("Thêm %3d -> vị trí %d:" % (price, pos), board)
    empty = []
    print("Bảng trống, thêm 59 -> vị trí", insert_sorted(empty, 59), empty)
```

Kết quả hiển thị trên Console:

```plaintext
Thêm  89 -> vị trí 1: [49, 79, 89, 99, 99, 149]
Thêm  99 -> vị trí 2: [49, 79, 89, 99, 99, 99, 149]
Thêm  29 -> vị trí 0: [49, 29, 79, 89, 99, 99, 99, 149]
Thêm 199 -> vị trí 7: [49, 29, 79, 89, 99, 99, 99, 149, 199]
Bảng trống, thêm 59 -> vị trí -1 [59]
```

Đối chiếu với kết quả đúng: 29 bị kẹt ở vị trí 1 sau 49, bảng không còn tăng dần; mọi vị trí trả về nhỏ hơn thật một đơn vị; món 99 mới được đặt trước hai món 99 cũ; bảng trống trả về vị trí −1.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại khi thêm 89 vào `[49, 79, 99, 99, 149]`: ghi `j`, phép so sánh, ô bị dịch, ô được đặt giá mới và giá trị trả về.
- Chạy tay khi thêm 29: vòng dịch dừng ở đâu và vì sao 29 không lên được ô 0?
- Thêm 99 khi bảng đã có hai món 99: món mới được đặt ở vị trí nào? Theo quy tắc của đề, phải là vị trí nào? Dòng nào gây khác biệt?
- Dòng nào làm vị trí trả về sai? Vì sao bảng trống trả về −1?
- Có bao nhiêu lỗi tất cả? Với mỗi lỗi, nêu dữ liệu nhỏ nhất làm lộ lỗi.
- Sau khi sửa, thêm một món vào bảng n món tốn nhiều nhất và ít nhất bao nhiêu phép so sánh? Khi nào xảy ra mỗi trường hợp?
- So với cách thêm vào cuối rồi gọi lại Insertion sort cho cả bảng, cách chèn một lượt có lợi gì về số phép so sánh khi bảng đã xếp sẵn?
- Ghi năm bộ dữ liệu thử: bảng trống; giá rẻ nhất; giá đắt nhất; giá trùng; giá ở giữa. Kèm bảng và vị trí mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `insert_sorted` trong `flash_sale.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng `sort()`, `sorted()`, `insert()`.
- Không sửa đoạn chạy thử.
- Chạy `python flash_sale.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex07`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-07 rồi chép các tệp vào kho: `flash_sale.py`, `test_flash_sale.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `flash_sale.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
