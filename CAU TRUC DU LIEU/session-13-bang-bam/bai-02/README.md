# Lỗi cập nhật trạng thái xe trên màn hình điều phối Xanh SM

### 1. Bối cảnh nghiệp vụ

![Màn hình điều phối hiện trạng thái cũ và đếm một xe thành nhiều xe.](minh_hoa.png)

*Màn hình điều phối hiện trạng thái cũ và đếm một xe thành nhiều xe.*

Bạn là kỹ sư phần mềm trong nhóm điều phối của Xanh SM.

Màn hình điều phối hiển thị **trạng thái hiện tại** của từng xe điện: `Sẵn sàng`, `Đang chở khách`, `Đang sạc`. Mỗi xe gửi trạng thái mới về máy chủ mỗi khi có thay đổi, nên trong một ca, cùng một mã xe có thể được cập nhật hàng trăm lần. Ứng dụng của khách dựa vào màn hình này để chọn xe gần nhất đang `Sẵn sàng`; báo sai trạng thái nghĩa là gửi khách cho một xe đang chở người khác.

Lớp `VehicleBoard` dùng bảng băm chaining (Lesson 02), viết theo đặc tả:

- Mỗi ô là list các cặp `[mã xe, trạng thái]`. Cặp phải là **list** (không phải tuple) để sửa được trạng thái tại chỗ.
- `put(code, status)`: duyệt ô của mã xe; gặp cặp có cùng mã thì **cập nhật** trạng thái rồi dừng (không tăng số xe); duyệt hết mà không gặp thì thêm cặp mới vào cuối ô và tăng `_size`.
- `get(code, default=None)`: trạng thái hiện tại của xe; không có thì trả `default`.
- `size()`: số xe khác nhau; `count_status(status)`: số xe đang có trạng thái đó (dùng cho ô số liệu trên màn hình).

Mã xe có dạng `XE` và 4 chữ số. Với bảng 8 ô, `XE1001` và `XE1009` cùng rơi vào ô 5: đây là cặp khóa dùng để thử trường hợp hai xe chung một ô.

Kịch bản kiểm tra (đoạn cuối tệp): thêm ba xe; cập nhật `XE1001` hai lần và `XE1009` một lần; in trạng thái hai xe, số xe, số xe theo từng trạng thái, và nội dung ô của `XE1001`.

Kết quả đúng cần hiển thị:

```plaintext
XE1001: Sẵn sàng | XE1009: Đang chở khách
Số xe: 3 | sẵn sàng: 1 | đang chở khách: 1
Ô của XE1001: [['XE1001', 'Sẵn sàng'], ['XE1009', 'Đang chở khách']]
```

### 2. Vấn đề hiện tại

Nhân viên điều phối phản ánh:

- Xe `XE1009` đã nhận khách nhưng màn hình vẫn hiện `Sẵn sàng`, nên hệ thống gửi thêm khách tới một xe đang chở người khác.
- Ô "Số xe đang hoạt động" tăng mỗi lần có xe đổi trạng thái: đầu ca 3 xe, giữa ca đã thành 6.
- Ô số liệu "sẵn sàng" và "đang chở khách" cộng lại lớn hơn số xe thật.

Nhắc lại kiến thức (Lesson 02):

- `put` có **hai nhánh**: khóa đã có thì cập nhật giá trị rồi kết thúc; khóa chưa có thì thêm cặp mới và tăng `_size`.
- Trong vòng `for pair in bucket`, `pair` là tên gọi tạm cho phần tử của list. Gán `pair = ...` chỉ đổi tên gọi đó trỏ sang đối tượng khác, phần tử trong ô không đổi. Muốn sửa cặp trong ô phải sửa **bên trong** đối tượng: `pair[1] = ...`.
- Tuple không sửa được sau khi tạo, nên cặp `[key, value]` dùng list.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `trang_thai_xe.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
class VehicleBoard:
    # Bảng băm chaining: mỗi ô là list các cặp [mã xe, trạng thái].
    # put(code, status): xe đã có thì cập nhật trạng thái (không tăng số xe), chưa có thì thêm cặp mới.
    # get(code, default=None): trạng thái hiện tại của xe; không có thì trả default.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, code):
        h = 0
        for ch in code:
            h = h * 31 + ord(ch)
        return h % self._capacity

    def put(self, code, status):
        bucket = self._buckets[self._index(code)]
        for pair in bucket:
            if pair[0] == code:
                pair = [code, status]
        bucket.append((code, status))
        self._size += 1

    def get(self, code, default=None):
        for pair in self._buckets[self._index(code)]:
            if pair[0] == code:
                return pair[1]
        return default

    def size(self):
        return self._size

    def count_status(self, status):
        total = 0
        for bucket in self._buckets:
            for pair in bucket:
                if pair[1] == status:
                    total += 1
        return total


board = VehicleBoard()
board.put("XE1001", "Sẵn sàng")
board.put("XE1009", "Sẵn sàng")
board.put("XE1002", "Đang sạc")
board.put("XE1001", "Đang chở khách")
board.put("XE1001", "Sẵn sàng")
board.put("XE1009", "Đang chở khách")
print("XE1001:", board.get("XE1001"), "| XE1009:", board.get("XE1009"))
print("Số xe:", board.size(), "| sẵn sàng:", board.count_status("Sẵn sàng"),
      "| đang chở khách:", board.count_status("Đang chở khách"))
print("Ô của XE1001:", board._buckets[board._index("XE1001")])
```

Kết quả hiển thị trên Console:

```plaintext
XE1001: Sẵn sàng | XE1009: Sẵn sàng
Số xe: 6 | sẵn sàng: 3 | đang chở khách: 2
Ô của XE1001: [('XE1001', 'Sẵn sàng'), ('XE1009', 'Sẵn sàng'), ('XE1001', 'Đang chở khách'), ('XE1001', 'Sẵn sàng'), ('XE1009', 'Đang chở khách')]
```

Đối chiếu với kết quả đúng: `get` trả trạng thái **đầu tiên** được thêm của mỗi xe (`XE1009` vẫn `Sẵn sàng`; `XE1001` hiện đúng chỉ vì trạng thái đầu và cuối trùng nhau), số xe là 6 thay vì 3, số liệu theo trạng thái cộng lại thành 5, và ô của `XE1001` chứa năm cặp dạng tuple.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay sáu lệnh `put` của kịch bản với mã hiện tại: ghi nội dung ô 5 và `_size` sau mỗi lệnh.
- Vì sao gán `pair = [code, status]` không làm đổi cặp trong ô? Vẽ hình hai tên gọi `pair` và phần tử của ô trước và sau phép gán.
- Sau dòng gán, hàm làm gì tiếp? Vì sao mỗi lần cập nhật lại thêm một cặp mới và tăng `_size`?
- Vì sao `get` trả trạng thái cũ chứ không phải trạng thái mới? Nếu đổi `get` sang trả cặp **cuối cùng** khớp mã thì lỗi có hết không? Vì sao đó không phải cách sửa đúng?
- Nếu chỉ sửa `pair = [code, status]` thành `pair[1] = status` mà vẫn giữ cách thêm cặp hiện tại, điều gì xảy ra ở lần cập nhật đầu tiên? Ghi đúng thông báo lỗi Python in ra.
- Sau khi sửa, mỗi xe chiếm đúng bao nhiêu cặp trong bảng? Với 100 xe cập nhật 100 lần mỗi xe, ô dài nhất của mã hiện tại và của mã đã sửa dài bao nhiêu?
- Ghi bốn bộ dữ liệu thử: cập nhật một xe ba lần; hai xe chung ô, cập nhật xe thứ hai; tra xe không có với `default`; đếm trạng thái sau nhiều lần cập nhật. Kèm kết quả mong đợi.
- Màn hình điều phối gọi `count_status` mỗi giây. Hàm này duyệt bao nhiêu cặp? Vì sao số cặp thừa do lỗi làm hàm này chậm dần trong ca?

**(2) Sửa lỗi**

- Sửa `put` trong `trang_thai_xe.py` đúng đặc tả hai nhánh. Không đổi tên lớp, phương thức, tham số.
- Không sửa `get`, `size`, `count_status`.
- Chạy `python trang_thai_xe.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex02`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-02 rồi chép các tệp vào kho: `trang_thai_xe.py`, `test_trang_thai_xe.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `trang_thai_xe.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
