# Lỗi tự mở rộng bảng tài xế của Xanh SM

### 1. Bối cảnh nghiệp vụ

![Màn hình theo dõi báo số tài xế gấp đôi thực tế và bảng không mở rộng đúng lúc.](minh_hoa.png)

*Màn hình theo dõi báo số tài xế gấp đôi thực tế và bảng không mở rộng đúng lúc.*

Bạn là kỹ sư phần mềm trong nhóm nền tảng của Xanh SM.

Mỗi khi mở thêm thành phố, số tài xế tăng từ vài chục lên hàng chục nghìn chỉ trong vài tháng. Nhóm không biết trước số tài xế, nên bảng tra tài xế `DriverIndex` phải **tự mở rộng** như Lesson 03: bắt đầu với 8 ô, và mỗi khi hệ số tải vượt ngưỡng thì tăng gấp đôi số ô.

Đặc tả của `DriverIndex`:

- `load_factor()`: số cặp chia số ô, là **số thực** (ví dụ 7 / 8 = 0,875).
- `put(code, name)`: mã đã có thì cập nhật tên, không đổi số cặp và không mở rộng. Mã mới thì thêm cặp, tăng `_size`, rồi nếu hệ số tải **lớn hơn** 0,75 thì gọi `_resize()`.
- `_resize()`: giữ lại list ô cũ, gấp đôi `_capacity`, tạo list ô mới toàn ô rỗng, rồi đặt **từng cặp** của các ô cũ vào ô theo `_index` mới. Số cặp `_size` không đổi.
- Ngưỡng 0,75 nghĩa là: bảng 8 ô mở rộng khi thêm tài xế thứ **7** (7 / 8 = 0,875); bảng 16 ô mở rộng khi thêm tài xế thứ **13**.

Nhóm vận hành có một màn hình theo dõi bảng, in số ô, số cặp (`size()`) và hệ số tải. Các con số này được dùng để quyết định cấp thêm bộ nhớ cho máy chủ, nên phải đúng.

Kịch bản kiểm tra (đoạn cuối tệp): thêm 13 tài xế `TX1001` đến `TX1013`; in số ô, `size()` và hệ số tải sau tài xế thứ 6, 7 và 13; cuối cùng đếm số tài xế tra đúng tên.

Kết quả đúng cần hiển thị:

```plaintext
Sau  6 tài xế:  8 ô, size  6, hệ số tải 0.75
Sau  7 tài xế: 16 ô, size  7, hệ số tải 0.4375
Sau 13 tài xế: 32 ô, size 13, hệ số tải 0.40625
Tra đúng: 13/13
```

### 2. Vấn đề hiện tại

Nhóm vận hành phản ánh:

- Màn hình theo dõi luôn hiện hệ số tải là 0.
- Sau tài xế thứ 6 bảng vẫn 8 ô (đúng), nhưng sau tài xế thứ 7 bảng vẫn chưa mở rộng; và sau 13 tài xế, `size()` báo **29**.
- Thử nhập 1.000 tài xế, màn hình báo `size()` là 2.024 và bảng 2.048 ô; nhóm hạ tầng suýt cấp gấp đôi bộ nhớ cho máy chủ.

Nhắc lại kiến thức (Lesson 03):

- Hệ số tải = số cặp / số ô. Phép `//` là chia lấy phần nguyên: `7 // 8` là `0`.
- Mở rộng: tạo bảng gấp đôi và **băm lại** mọi khóa vì chỉ số ô phụ thuộc số ô.
- `_resize` chỉ di chuyển các cặp đã có, không thêm khóa mới, nên không được làm đổi `_size`. Gọi `put` bên trong `_resize` làm `_size` tăng thêm mỗi cặp một lần, và có thể kích hoạt thêm một lần mở rộng ngay giữa lúc đang mở rộng.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `bang_tai_xe_mo_rong.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
class DriverIndex:
    # Bảng băm chaining tự mở rộng (Lesson 03).
    # load_factor(): số cặp chia số ô (số thực, ví dụ 7 / 8 = 0.875).
    # put: sau khi THÊM khóa mới, nếu hệ số tải lớn hơn 0.75 thì gọi _resize().
    # _resize(): gấp đôi số ô, đặt lại MỌI cặp vào ô theo _index mới; số cặp không đổi.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, code):
        h = 0
        for ch in code:
            h = h * 31 + ord(ch)
        return h % self._capacity

    def put(self, code, name):
        bucket = self._buckets[self._index(code)]
        for pair in bucket:
            if pair[0] == code:
                pair[1] = name
                return
        bucket.append([code, name])
        self._size += 1
        if self.load_factor() >= 0.75:
            self._resize()

    def get(self, code, default=None):
        for pair in self._buckets[self._index(code)]:
            if pair[0] == code:
                return pair[1]
        return default

    def size(self):
        return self._size

    def load_factor(self):
        return self._size // self._capacity

    def _resize(self):
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        for bucket in old_buckets:
            for pair in bucket:
                self.put(pair[0], pair[1])


index = DriverIndex()
for number in range(1, 14):
    index.put("TX%04d" % (1000 + number), "Tài xế %d" % number)
    if number in (6, 7, 13):
        print("Sau %2d tài xế: %2d ô, size %2d, hệ số tải %s" % (number, index._capacity, index.size(), index.load_factor()))
found = sum(1 for number in range(1, 14) if index.get("TX%04d" % (1000 + number)) == "Tài xế %d" % number)
print("Tra đúng: %d/13" % found)
```

Kết quả hiển thị trên Console:

```plaintext
Sau  6 tài xế:  8 ô, size  6, hệ số tải 0
Sau  7 tài xế:  8 ô, size  7, hệ số tải 0
Sau 13 tài xế: 32 ô, size 29, hệ số tải 0
Tra đúng: 13/13
```

Đối chiếu với kết quả đúng: hệ số tải in ra luôn là 0, bảng chưa mở rộng ở tài xế thứ 7, và sau 13 tài xế `size()` là 29 thay vì 13. Tra cứu vẫn đúng tên nên nhóm chỉ phát hiện lỗi khi nhìn màn hình theo dõi.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay 13 lệnh `put` với mã hiện tại: ghi `_size`, `_capacity`, `load_factor()` sau mỗi lệnh và đánh dấu lúc nào `_resize` được gọi.
- Vì sao `load_factor()` của mã hiện tại chỉ trả 0 hoặc 1 với dữ liệu kịch bản? Với điều kiện `>= 0.75`, bảng mở rộng lần đầu ở tài xế thứ mấy?
- Trong `_resize` của mã hiện tại, mỗi lệnh `self.put(...)` làm gì với `_size`? Sau lần mở rộng đầu tiên `_size` là bao nhiêu? Vẽ chuỗi các lần gọi nếu `put` bên trong `_resize` lại gọi `_resize`.
- Nếu chỉ sửa `//` thành `/` mà giữ nguyên `_resize` gọi `put`, chạy lại kịch bản và ghi kết quả. Lỗi nào còn lại?
- Đặc tả ghi "lớn hơn 0,75". Với `>=`, bảng 8 ô mở rộng ở tài xế thứ mấy? Với 1.000 tài xế, hai điều kiện cho số ô cuối cùng bằng nhau hay khác nhau (chạy thử)?
- Sau khi sửa, với 100 tài xế, bảng mở rộng mấy lần, ở tài xế thứ mấy, và có tổng bao nhiêu cặp được băm lại?
- Ghi năm bộ dữ liệu thử: 6 tài xế; 7 tài xế; cập nhật tên 20 lần một tài xế; 100 tài xế (mọi cặp ở đúng ô); tra mã không có. Kèm kết quả mong đợi.
- Vì sao gấp đôi số ô mà không cộng thêm một số ô cố định (ví dụ thêm 8 ô)? Nêu số lần mở rộng của hai cách khi có 1.000 tài xế.

**(2) Sửa lỗi**

- Sửa `put`, `load_factor`, `_resize` trong `bang_tai_xe_mo_rong.py` đúng đặc tả. Không đổi tên lớp, phương thức, tham số.
- `_resize` không gọi `put`.
- Chạy `python bang_tai_xe_mo_rong.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex04`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-04 rồi chép các tệp vào kho: `bang_tai_xe_mo_rong.py`, `test_bang_tai_xe_mo_rong.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `bang_tai_xe_mo_rong.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
