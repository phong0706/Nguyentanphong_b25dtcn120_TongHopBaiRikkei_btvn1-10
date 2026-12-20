# Lỗi bộ nhớ đệm báo giá cước của Xanh SM

### 1. Bối cảnh nghiệp vụ

![Khách thấy giá ô tô bằng giá xe máy, và giờ cao điểm ứng dụng vẫn hiện giá giờ thường.](minh_hoa.png)

*Khách thấy giá ô tô bằng giá xe máy, và giờ cao điểm ứng dụng vẫn hiện giá giờ thường.*

Bạn là kỹ sư phần mềm trong nhóm định giá của Xanh SM.

Mỗi khi khách nhập điểm đón và điểm đến, ứng dụng hiện **giá cước dự kiến** cho từng loại xe (`Bike`, `Car`). Giá do một dịch vụ tính giá riêng trả về; mỗi lần gọi dịch vụ tốn vài trăm mili giây và tốn phí hạ tầng. Rất nhiều khách hỏi giá cho cùng một quãng đường (ví dụ từ sân bay về trung tâm), nên nhóm thêm **bộ nhớ đệm** bằng dict (Lesson 04): dùng thêm bộ nhớ để đổi lấy tốc độ.

Đặc tả lớp `QuoteCache`:

- Khóa của bộ nhớ đệm là tuple `(quãng đường làm tròn tới 0,1 km, loại xe)`. Tuple hashable nên làm khóa dict được (Lesson 01). Ví dụ 5,24 km và 5,2 km là cùng một khóa; 5,8 km là khóa khác.
- `quote(distance_km, vehicle)`: khóa đã có thì trả giá đã lưu, **không** gọi dịch vụ; chưa có thì gọi dịch vụ với quãng đường **đã làm tròn**, lưu giá rồi trả.
- `reset()`: xóa hết giá đã lưu. Nhóm gọi hàm này mỗi khi hệ số giờ cao điểm (`surge`) đổi, vì giá cũ không còn đúng.
- `size()`: số giá đang lưu.

Lớp `PricingService` (có sẵn) mô phỏng dịch vụ tính giá và đếm số lần bị gọi trong `calls`.

Kịch bản kiểm tra (đoạn cuối tệp): hỏi giá `Bike` và `Car` cho 5,2 km; hỏi `Bike` cho 5,8 km và 5,24 km; hỏi lại `Car` 5,2 km 1.000 lần; in số lần gọi dịch vụ; rồi đổi sang giờ cao điểm (hệ số 1,5), gọi `reset()` và hỏi lại.

Kết quả đúng cần hiển thị:

```plaintext
Bike 5.2 km: 35400 | Car 5.2 km: 90700
Bike 5.8 km: 37900 | Bike 5.24 km: 35400
Số lần gọi dịch vụ: 3 | số giá đã lưu: 3
Giờ cao điểm, Car 5.2 km: 136100 | giá đã lưu: 1
```

### 2. Vấn đề hiện tại

Khách và nhóm vận hành phản ánh:

- Giá `Car` hiện **bằng giá `Bike`** cho cùng quãng đường; khách đặt `Car` rồi bị tính giá cao hơn nhiều so với giá đã thấy.
- Quãng đường 5,2 km và 5,8 km hiện cùng một giá.
- Vào giờ cao điểm, ứng dụng vẫn hiện giá giờ thường dù nhóm đã gọi `reset()`; công ty chịu lỗ phần chênh lệch.

Nhắc lại kiến thức (Lesson 04, Lesson 01):

- Bộ nhớ đệm: khóa phải chứa **mọi** thông tin làm thay đổi kết quả. Thiếu một thông tin thì hai yêu cầu khác nhau dùng chung một giá.
- Khóa ghép nhiều thông tin dùng tuple, ví dụ `(5.2, "Car")`. List không làm khóa được (`TypeError: unhashable type: 'list'`).
- `int(5.8)` là `5` (bỏ phần thập phân); `round(5.24, 1)` là `5.2`.
- `self._cache.clear` chỉ là **tên** của phương thức; phải có dấu ngoặc `clear()` thì phương thức mới chạy.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `bao_gia.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
class PricingService:
    """Có sẵn. Mô phỏng dịch vụ tính giá: mỗi lần gọi tốn thời gian và chi phí, nên đếm số lần gọi."""

    BASE = {"Bike": 13000, "Car": 20000}
    PER_KM = {"Bike": 4300, "Car": 13600}

    def __init__(self):
        self.calls = 0
        self.surge = 1.0

    def price(self, distance_km, vehicle):
        """Có sẵn. Cước (đồng, làm tròn tới 100) cho quãng đường và loại xe, nhân hệ số giờ cao điểm."""
        self.calls += 1
        raw = (self.BASE[vehicle] + self.PER_KM[vehicle] * distance_km) * self.surge
        return int(round(raw / 100)) * 100


class QuoteCache:
    # Bộ nhớ đệm báo giá. Khóa là (quãng đường làm tròn tới 0,1 km, loại xe).
    # quote: khóa đã có thì trả giá đã lưu; chưa có thì gọi dịch vụ (với quãng đường đã làm tròn), lưu rồi trả.
    # reset(): xóa hết giá đã lưu (gọi khi hệ số giờ cao điểm thay đổi).
    def __init__(self, service):
        self._service = service
        self._cache = {}

    def quote(self, distance_km, vehicle):
        key = int(distance_km)
        if key not in self._cache:
            self._cache[key] = self._service.price(distance_km, vehicle)
        return self._cache[key]

    def reset(self):
        self._cache.clear

    def size(self):
        return len(self._cache)


service = PricingService()
cache = QuoteCache(service)
print("Bike 5.2 km:", cache.quote(5.2, "Bike"), "| Car 5.2 km:", cache.quote(5.2, "Car"))
print("Bike 5.8 km:", cache.quote(5.8, "Bike"), "| Bike 5.24 km:", cache.quote(5.24, "Bike"))
for _ in range(1000):
    cache.quote(5.2, "Car")
print("Số lần gọi dịch vụ:", service.calls, "| số giá đã lưu:", cache.size())
service.surge = 1.5
cache.reset()
print("Giờ cao điểm, Car 5.2 km:", cache.quote(5.2, "Car"), "| giá đã lưu:", cache.size())
```

Kết quả hiển thị trên Console:

```plaintext
Bike 5.2 km: 35400 | Car 5.2 km: 35400
Bike 5.8 km: 35400 | Bike 5.24 km: 35400
Số lần gọi dịch vụ: 1 | số giá đã lưu: 1
Giờ cao điểm, Car 5.2 km: 35400 | giá đã lưu: 1
```

Đối chiếu với kết quả đúng: `Car` có giá của `Bike`; 5,8 km có giá của 5,2 km; 5,24 km không dùng chung giá với 5,2 km theo đặc tả mà dùng giá đã lưu của khóa `5`; sau `reset()` bộ nhớ đệm vẫn còn giá cũ.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `quote` của mã hiện tại trên bốn lần hỏi giá đầu tiên của kịch bản: ghi khóa, có gọi dịch vụ không, `_cache` sau mỗi lần.
- Vì sao `Car` 5,2 km trả giá của `Bike`? Khóa thiếu thông tin gì? Vì sao không dùng list `[quãng đường, loại xe]` làm khóa?
- Phân biệt `int(distance_km)` và `round(distance_km, 1)` với 5,2; 5,24; 5,8; 5,25 km. Khóa nào trùng nhau trong mỗi cách?
- Theo đặc tả, dịch vụ phải được gọi với quãng đường đã làm tròn. Nếu gọi với quãng đường gốc, giá lưu trong bộ nhớ đệm phụ thuộc vào điều gì? Cho ví dụ hai thứ tự hỏi giá cho ra giá khác nhau cho cùng một khóa.
- Vì sao `self._cache.clear` không xóa gì và Python không báo lỗi? Sửa thế nào?
- Sau khi sửa, kịch bản gọi dịch vụ bao nhiêu lần? Không có bộ nhớ đệm thì bao nhiêu lần? Nếu mỗi lần gọi tốn 300 ms, tiết kiệm được bao nhiêu thời gian?
- Ghi năm bộ dữ liệu thử: cùng quãng đường hai loại xe; hai quãng đường làm tròn về cùng 0,1 km; hỏi lại sau `reset()`; giờ cao điểm đổi mà không `reset()`; 1.000 lần hỏi cùng khóa. Kèm kết quả mong đợi.
- Bộ nhớ đệm này có lớn mãi không? Ước lượng số khóa tối đa nếu quãng đường từ 0,1 đến 50 km và có 2 loại xe. Khi nào bộ nhớ đệm không đáng dùng?

**(2) Sửa lỗi**

- Sửa `quote` và `reset` của `QuoteCache` trong `bao_gia.py`. Không đổi tên lớp, phương thức, tham số; không sửa `PricingService`.
- Chạy `python bao_gia.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 4 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex08`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-08 rồi chép các tệp vào kho: `bao_gia.py`, `test_bao_gia.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `bao_gia.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
