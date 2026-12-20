# Lỗi hàm băm trong danh bạ tài xế của Xanh SM

### 1. Bối cảnh nghiệp vụ

![Tổng đài viên chờ vài giây cho mỗi lần tra tài xế, trong khi bảng băm lẽ ra trả lời ngay.](minh_hoa.png)

*Tổng đài viên chờ vài giây cho mỗi lần tra tài xế, trong khi bảng băm lẽ ra trả lời ngay.*

Bạn là kỹ sư phần mềm trong nhóm điều phối của Xanh SM, hãng taxi và xe ôm công nghệ dùng xe điện.

Tổng đài viên tra **tên tài xế theo mã tài xế** hàng trăm lần mỗi ca: khách gọi báo để quên đồ, tài xế gọi xin hỗ trợ, bộ phận an toàn cần xác minh người đang chở khách. Mã tài xế có dạng `TX` theo sau là các chữ số, ví dụ `TX1001`. Số tài xế lên tới hàng chục nghìn ở mỗi thành phố, nên nhóm đã cài **danh bạ tài xế** bằng bảng băm chaining (Lesson 02) thay vì list.

Lớp `DriverTable` được viết theo đặc tả sau:

- `DriverTable(capacity)`: bảng có `capacity` ô; mỗi ô là list các cặp `[mã, tên]`.
- `_index(code)`: hàm băm cố định của nhóm: `h` bắt đầu bằng 0; với từng ký tự `ch` của mã, `h = h * 31 + ord(ch)`; chỉ số ô là `h % số ô của bảng`.
- `put(code, name)`: mã đã có thì cập nhật tên, chưa có thì thêm cặp mới vào cuối ô.
- `get(code, default=None)`: trả tên, không có thì trả `default`.
- `used_buckets()`, `longest_bucket()`: số ô đang có ít nhất một cặp; số cặp của ô dài nhất. Hai hàm này dùng để theo dõi sức khỏe của bảng.

Mỗi lần tra, `get` chỉ duyệt **một ô**. Vì vậy tốc độ tra phụ thuộc vào việc các mã có được rải đều ra nhiều ô hay không: nếu hàng nghìn mã dồn vào vài ô, mỗi lần tra phải so sánh hàng nghìn cặp, không khác gì tìm trong list.

Kịch bản kiểm tra (đoạn cuối tệp): tạo bảng 16 ô, thêm 12 tài xế, trong đó có các mã chỉ khác nhau ở thứ tự chữ số (`TX1001`, `TX1010`, `TX1100`); in chỉ số ô của vài mã, số ô đang dùng, ô dài nhất, rồi tra hai mã.

Kết quả đúng cần hiển thị:

```plaintext
Số tài xế: 12 | số ô: 16
Ô của TX1001, TX1010, TX2100: 4 2 3
Số ô đang dùng: 9 | ô dài nhất: 2 cặp
TX2100 -> Tài xế 12 | TX9999 -> không có
```

### 2. Vấn đề hiện tại

Tổng đài viên và nhóm vận hành phản ánh:

- Ở thành phố lớn, tra một tài xế mất vài giây, trong khi lúc thử với vài chục tài xế thì rất nhanh.
- Bảng theo dõi sức khỏe cho thấy bảng 16 ô nhưng chỉ có tối đa 8 ô từng được dùng; các ô từ 8 đến 15 luôn rỗng, kể cả khi bảng được tạo với 32.768 ô.
- Các mã chỉ khác nhau ở thứ tự chữ số (`TX1001`, `TX1010`, `TX1100`) luôn nằm chung một ô.

Nhắc lại kiến thức (Lesson 01, 02):

- Hàm băm biến khóa thành chỉ số ô. Cùng khóa luôn cho cùng chỉ số; khóa khác nhau **nên** cho chỉ số khác nhau càng nhiều càng tốt.
- Nhân `h` với 31 trước khi cộng mã ký tự tiếp theo làm **thứ tự** ký tự ảnh hưởng tới kết quả. Chỉ cộng mã các ký tự thì mọi hoán vị của cùng các ký tự cho cùng `h`.
- Chỉ số ô phải nằm trong khoảng `0` đến `số ô − 1` của **chính bảng đó**.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `danh_ba_tai_xe.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
class DriverTable:
    # Bảng băm chaining: mỗi ô là list các cặp [mã tài xế, tên tài xế].
    # Hàm băm theo đặc tả: h bắt đầu bằng 0, với từng ký tự ch: h = h * 31 + ord(ch);
    # chỉ số ô là h chia lấy dư cho số ô hiện có của bảng.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, code):
        h = 0
        for ch in code:
            h = h + ord(ch)
        return h % 8

    def put(self, code, name):
        bucket = self._buckets[self._index(code)]
        for pair in bucket:
            if pair[0] == code:
                pair[1] = name
                return
        bucket.append([code, name])
        self._size += 1

    def get(self, code, default=None):
        for pair in self._buckets[self._index(code)]:
            if pair[0] == code:
                return pair[1]
        return default

    def used_buckets(self):
        return sum(1 for bucket in self._buckets if bucket)

    def longest_bucket(self):
        return max(len(bucket) for bucket in self._buckets)


table = DriverTable(16)
codes = ["TX1001", "TX1002", "TX1003", "TX1004", "TX1005", "TX1006",
         "TX1010", "TX1100", "TX2001", "TX1020", "TX1200", "TX2100"]
for number, code in enumerate(codes, 1):
    table.put(code, "Tài xế %d" % number)
print("Số tài xế:", table._size, "| số ô:", table._capacity)
print("Ô của TX1001, TX1010, TX2100:", table._index("TX1001"), table._index("TX1010"), table._index("TX2100"))
print("Số ô đang dùng:", table.used_buckets(), "| ô dài nhất:", table.longest_bucket(), "cặp")
print("TX2100 ->", table.get("TX2100"), "| TX9999 ->", table.get("TX9999", "không có"))
```

Kết quả hiển thị trên Console:

```plaintext
Số tài xế: 12 | số ô: 16
Ô của TX1001, TX1010, TX2100: 6 6 7
Số ô đang dùng: 6 | ô dài nhất: 5 cặp
TX2100 -> Tài xế 12 | TX9999 -> không có
```

Đối chiếu với kết quả đúng: `TX1001` và `TX1010` rơi vào cùng ô 6, bảng 16 ô chỉ dùng 6 ô (đều dưới 8) và có ô chứa 5 cặp. Kết quả tra vẫn đúng tên, nên lỗi không lộ ra ở các test chức năng thông thường mà chỉ lộ ra khi dữ liệu lớn.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `_index("TX1001")` và `_index("TX1010")` với mã hiện tại: ghi `h` sau từng ký tự. Vì sao hai mã cho cùng `h`?
- Với mã gồm `TX` và 5 chữ số, giá trị `h` của mã hiện tại nằm trong khoảng nào? Từ đó, dù bảng có 32.768 ô thì tối đa bao nhiêu ô có thể được dùng?
- Dòng nào làm các ô từ 8 trở đi luôn rỗng? Sửa thế nào để chỉ số luôn nằm trong `0` đến `số ô − 1` của bảng hiện tại?
- Chạy tay lại `_index("TX1001")` và `_index("TX1010")` với hàm băm đúng đặc tả trên bảng 16 ô (chỉ cần ghi `h % 16` sau mỗi ký tự để số nhỏ). Hai mã còn chung ô không?
- Với 20.000 tài xế, ô dài nhất của mã hiện tại là bao nhiêu cặp (chạy thử để biết)? Sau khi sửa là bao nhiêu? Một lần `get` trung bình phải so sánh bao nhiêu cặp trong mỗi trường hợp?
- Vì sao `put` và `get` vẫn trả đúng tên dù hàm băm kém? Lỗi hàm băm ảnh hưởng tới điều gì: tính đúng hay tốc độ?
- Ghi bốn bộ dữ liệu thử: hai mã hoán vị chữ số; một mã có chỉ số lớn hơn 8 trên bảng 16 ô; mã không có trong bảng; cập nhật tên của mã đã có. Kèm kết quả mong đợi.
- Nếu sau này nhóm tăng số ô của bảng từ 16 lên 32 nhưng quên sửa lỗi ở dòng `return`, điều gì xảy ra với 16 ô mới?

**(2) Sửa lỗi**

- Sửa `_index` trong `danh_ba_tai_xe.py` đúng đặc tả. Không đổi tên lớp, phương thức, tham số.
- Không sửa `put`, `get`, `used_buckets`, `longest_bucket`.
- Chạy `python danh_ba_tai_xe.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex01`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-01 rồi chép các tệp vào kho: `danh_ba_tai_xe.py`, `test_danh_ba_tai_xe.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `danh_ba_tai_xe.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
