# Lỗi tra cước chuyến đi cho tổng đài Xanh SM

### 1. Bối cảnh nghiệp vụ

![Khách khiếu nại cước, tổng đài tra mã chuyến có thật nhưng hệ thống báo không tìm thấy.](minh_hoa.png)

*Khách khiếu nại cước, tổng đài tra mã chuyến có thật nhưng hệ thống báo không tìm thấy.*

Bạn là kỹ sư phần mềm trong nhóm chăm sóc khách hàng của Xanh SM.

Khi khách gọi khiếu nại về cước, nhân viên tổng đài nhập **mã chuyến** (dạng `CX` và các chữ số) để xem cước đã thu. Mỗi ngày có hàng trăm nghìn chuyến, nên sổ cước được cài bằng bảng băm chaining (Lesson 02) với lớp `TripLedger`:

- Mỗi ô là list các cặp `[mã chuyến, cước]`; cước là số nguyên (đồng).
- `put(code, fare)`: thêm chuyến hoặc cập nhật cước (đã đúng, không cần sửa).
- `get(code, default=None)`: duyệt **các cặp trong ô** của mã chuyến; gặp mã thì trả cước; hết ô thì trả `default`.
- Chuyến dùng mã khuyến mãi miễn phí có cước **0 đồng**. Đây vẫn là một chuyến có thật và phải tra được.

Hàm `fare_message(ledger, code)` tạo dòng hiển thị cho nhân viên:

```plaintext
Chuyến CX0001: 125.000đ
Chuyến CX0009: 0đ
Không tìm thấy chuyến CX0099
```

Hàm `money(amount)` (có sẵn) in số tiền có dấu chấm. Với bảng 8 ô, `CX0001` và `CX0009` cùng rơi vào ô 6; `CX0017` và `CX0028` cùng rơi vào ô 3.

Kịch bản kiểm tra (đoạn cuối tệp): thêm năm chuyến, trong đó có chuyến miễn phí `CX0009`; in dòng hiển thị của năm mã (một mã không có); rồi tra mã không có với `default` là `-1`.

Kết quả đúng cần hiển thị:

```plaintext
Chuyến CX0001: 125.000đ
Chuyến CX0009: 0đ
Chuyến CX0017: 230.000đ
Chuyến CX0028: 61.000đ
Không tìm thấy chuyến CX0099
Cước CX0099 (mặc định -1): -1
```

### 2. Vấn đề hiện tại

Tổng đài phản ánh:

- Một số chuyến có thật bị báo "Không tìm thấy", trong khi chuyến khác cùng ngày vẫn tra được. Nhóm kiểm tra thấy các chuyến này đều nằm chung ô với một chuyến được thêm trước.
- Mọi chuyến miễn phí đều bị báo "Không tìm thấy", khách nghĩ chuyến của mình bị mất dữ liệu.
- Màn hình kiểm tra dữ liệu dùng `get(code, -1)` để phân biệt "không có chuyến" với "cước 0 đồng", nhưng luôn nhận `None`.

Nhắc lại kiến thức (Lesson 02):

- Va chạm luôn có thể xảy ra: nhiều mã chung một ô. Vì vậy `get` phải **duyệt hết** các cặp trong ô của khóa, không chỉ cặp đầu tiên.
- `get(key, default=None)` trả `default` khi không có khóa. Người gọi tự chọn `default` để phân biệt "không có" với một giá trị hợp lệ.
- Trong Python, `if fare:` coi `0`, `""`, `None`, list rỗng đều là sai. Kiểm tra "không có" phải so sánh rõ ràng với giá trị đánh dấu, ví dụ `fare is None`.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `tra_cuu_chuyen.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 125000 thành "125.000"."""
    return f"{amount:,}".replace(",", ".")


class TripLedger:
    # Bảng băm chaining: mỗi ô là list các cặp [mã chuyến, cước (số nguyên, đồng)].
    # get(code, default=None): duyệt các cặp trong ô của mã chuyến; không có thì trả default.
    # Chuyến dùng mã miễn phí có cước 0 đồng: vẫn là một chuyến có thật.
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, code):
        h = 0
        for ch in code:
            h = h * 31 + ord(ch)
        return h % self._capacity

    def put(self, code, fare):
        bucket = self._buckets[self._index(code)]
        for pair in bucket:
            if pair[0] == code:
                pair[1] = fare
                return
        bucket.append([code, fare])
        self._size += 1

    def get(self, code, default=None):
        bucket = self._buckets[self._index(code)]
        if bucket and bucket[0][0] == code:
            return bucket[0][1]
        return None


def fare_message(ledger, code):
    fare = ledger.get(code)
    if fare:
        return "Chuyến " + code + ": " + money(fare) + "đ"
    return "Không tìm thấy chuyến " + code


ledger = TripLedger()
for code, fare in [("CX0001", 125000), ("CX0002", 48000), ("CX0009", 0), ("CX0017", 230000), ("CX0028", 61000)]:
    ledger.put(code, fare)
for code in ("CX0001", "CX0009", "CX0017", "CX0028", "CX0099"):
    print(fare_message(ledger, code))
print("Cước CX0099 (mặc định -1):", ledger.get("CX0099", -1))
```

Kết quả hiển thị trên Console:

```plaintext
Chuyến CX0001: 125.000đ
Không tìm thấy chuyến CX0009
Chuyến CX0017: 230.000đ
Không tìm thấy chuyến CX0028
Không tìm thấy chuyến CX0099
Cước CX0099 (mặc định -1): None
```

Đối chiếu với kết quả đúng: `CX0009` và `CX0028` có thật nhưng bị báo không tìm thấy, và `get("CX0099", -1)` trả `None` thay vì `-1`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Ghi nội dung ô 6 và ô 3 sau năm lệnh `put` của kịch bản.
- Chạy tay `get("CX0028")` với mã hiện tại: hàm xem những cặp nào? Vì sao trả `None` dù chuyến có trong bảng?
- Với mã hiện tại, `CX0017` tra được còn `CX0028` thì không, dù hai chuyến chung ô. Điều gì quyết định chuyến nào tra được?
- Dòng nào làm `get("CX0099", -1)` trả `None`? Sửa theo đặc tả.
- Sau khi sửa `get`, chạy lại kịch bản: `CX0009` có hiện đúng chưa? Vì sao `fare_message` vẫn báo không tìm thấy? Giá trị nào khác cũng bị `if fare:` coi là "không có"?
- Đề xuất cách `fare_message` phân biệt chuyến 0 đồng với chuyến không có. So sánh hai cách: kiểm tra `fare is None`, hoặc gọi `get(code, -1)` rồi so với `-1`. Cách nào an toàn hơn nếu sau này có cước âm (hoàn tiền)?
- Ghi năm bộ dữ liệu thử: chuyến đầu ô; chuyến thứ hai, thứ ba trong cùng ô; chuyến 0 đồng; mã không có với và không có `default`; bảng rỗng. Kèm kết quả mong đợi.
- Với hàm băm rải đều, sửa `get` để duyệt cả ô có làm tra cứu chậm đi đáng kể không? Một lần `get` trung bình so sánh bao nhiêu cặp khi hệ số tải là 0,5?

**(2) Sửa lỗi**

- Sửa `get` của `TripLedger` và hàm `fare_message` trong `tra_cuu_chuyen.py`. Không đổi tên lớp, hàm, tham số, thông báo.
- Không sửa `put`, `_index`, `money`.
- Chạy `python tra_cuu_chuyen.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex03`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-03 rồi chép các tệp vào kho: `tra_cuu_chuyen.py`, `test_tra_cuu_chuyen.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `tra_cuu_chuyen.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
