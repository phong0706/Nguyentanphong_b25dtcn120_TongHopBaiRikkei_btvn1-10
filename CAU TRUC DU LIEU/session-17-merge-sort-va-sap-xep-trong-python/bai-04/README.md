# Lỗi hai nút sắp xếp chuyến trên ứng dụng FUTA

### 1. Bối cảnh nghiệp vụ

![Khách bấm "Giá thấp đến cao" thấy chuyến 09:15 đứng trước 05:30, còn màn hình quản trị mất thứ tự mở bán.](minh_hoa.png)

*Khách bấm "Giá thấp đến cao" thấy chuyến 09:15 đứng trước 05:30, còn màn hình quản trị mất thứ tự mở bán.*

Bạn là kỹ sư phần mềm trong nhóm tìm chuyến của ứng dụng FUTA Bus Lines (xe Phương Trang).

Mỗi chuyến là một tuple `(mã chuyến, giờ khởi hành, giá, điểm đánh giá)`, ví dụ `("FT105", "13:00", 290, 4.6)`; giờ dạng `"HH:MM"` nên so sánh chuỗi cho đúng thứ tự thời gian. List chuyến của một tuyến được lưu **theo thứ tự mở bán**, và màn hình quản trị cần giữ đúng thứ tự này.

Màn hình tìm chuyến có hai nút, nhóm viết bằng `sorted` của Python (Lesson 04):

- **"Giá thấp đến cao"** → `by_price(trips)`: giá tăng dần; **cùng giá thì giờ khởi hành sớm trước**.
- **"Đánh giá cao nhất"** → `by_rating(trips)`: điểm đánh giá giảm dần; **cùng điểm thì giá thấp trước**.

Cả hai hàm trả **list mới** và **không sửa** list vào. Hàm `codes` (có sẵn) in mã chuyến nối bằng dấu phẩy.

Kịch bản kiểm tra (đoạn cuối tệp): tuyến TP.HCM – Đà Lạt có sáu chuyến theo thứ tự mở bán FT105 (13:00, 290, 4.6), FT103 (09:15, 250, 4.6), FT102 (07:00, 310, 4.8), FT108 (06:30, 290, 4.9), FT101 (05:30, 250, 4.8), FT110 (10:00, 275, 4.6). In kết quả hai nút, rồi in lại thứ tự mở bán.

Kết quả đúng cần hiển thị:

```plaintext
Giá thấp đến cao: FT101, FT103, FT110, FT108, FT105, FT102
Đánh giá cao nhất: FT108, FT101, FT102, FT103, FT110, FT105
Thứ tự mở bán: FT105, FT103, FT102, FT108, FT101, FT110
```

### 2. Vấn đề hiện tại

Khách hàng và nhân viên quản trị phản ánh:

- Bấm "Giá thấp đến cao": hai chuyến 250 nghìn hiện 09:15 trước 05:30.
- Bấm "Đánh giá cao nhất": trong nhóm 4.6 điểm, chuyến 290 nghìn lại đứng trước chuyến 250 nghìn.
- Sau khi khách bấm "Giá thấp đến cao", màn hình quản trị không còn đúng thứ tự mở bán.

Nhắc lại kiến thức (Lesson 04):

- `sorted(a)` tạo list mới; `a.sort()` xếp tại chỗ và trả `None`.
- Khóa tuple: phần đầu là tiêu chí chính, phần sau là tiêu chí phụ. Cột số cần giảm dần thì **đổi dấu**; `reverse=True` đảo chiều **cả tuple**.
- `sorted` ổn định: khóa bằng nhau thì giữ thứ tự trong list vào; nhưng thứ tự vào ở đây là thứ tự mở bán, không phải thứ tự giờ.
- Khi kiểm tra kết quả xếp nhiều tiêu chí, luôn nhìn vào **nhóm bằng nhau** ở tiêu chí chính.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `sap_xep_chuyen.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def by_price(trips):
    # List: giá tăng dần, cùng giá thì giờ khởi hành sớm trước.
    trips.sort(key=lambda t: t[2])
    return trips


def by_rating(trips):
    # List mới: điểm đánh giá giảm dần, cùng điểm thì giá thấp trước.
    return sorted(trips, key=lambda t: (t[3], t[2]), reverse=True)


def codes(trips):
    """Có sẵn. Dòng hiển thị: mã chuyến nối bằng dấu phẩy."""
    return ", ".join(t[0] for t in trips)


if __name__ == "__main__":
    # (mã chuyến, giờ khởi hành, giá nghìn đồng, điểm đánh giá), theo thứ tự mở bán
    trips = [("FT105", "13:00", 290, 4.6), ("FT103", "09:15", 250, 4.6), ("FT102", "07:00", 310, 4.8),
             ("FT108", "06:30", 290, 4.9), ("FT101", "05:30", 250, 4.8), ("FT110", "10:00", 275, 4.6)]
    print("Giá thấp đến cao:", codes(by_price(trips)))
    print("Đánh giá cao nhất:", codes(by_rating(trips)))
    print("Thứ tự mở bán:", codes(trips))
```

Kết quả hiển thị trên Console:

```plaintext
Giá thấp đến cao: FT103, FT101, FT110, FT105, FT108, FT102
Đánh giá cao nhất: FT108, FT102, FT101, FT105, FT110, FT103
Thứ tự mở bán: FT103, FT101, FT110, FT105, FT108, FT102
```

Đối chiếu với kết quả đúng: cả ba dòng đều sai. Nhóm 250 nghìn ở dòng đầu sai thứ tự giờ; nhóm 4.8 và 4.6 điểm ở dòng hai xếp giá giảm dần; dòng cuối cho thấy list gốc đã bị đổi.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Với `by_price` hiện tại, ghi khóa của từng chuyến và kết quả; vì sao FT103 đứng trước FT101? Tính ổn định giải thích điều này thế nào?
- Dòng nào làm thứ tự mở bán bị mất? Vì sao `by_price` vẫn "trả về list đã xếp" mà dòng in cuối lại sai?
- Nếu chỉ sửa thành `return trips.sort(key=...)` thì `by_price` trả về gì và dòng in đầu báo lỗi gì?
- Với `by_rating` hiện tại, ghi khóa `(điểm, giá)` của sáu chuyến và thứ tự sau khi đảo; chỉ ra nhóm bằng điểm bị sai.
- Viết khóa đúng cho hai hàm và giải thích vì sao khóa của `by_rating` không cần `reverse`.
- Có cách nào viết `by_rating` bằng hai lượt `sorted` (tiêu chí phụ trước, chính sau)? Viết ra và tự chạy để so với khóa tuple.
- Độ phức tạp thời gian và bộ nhớ phụ của `sorted` trên n chuyến (Lesson 03, 04).
- Ghi bốn bộ dữ liệu thử: list rỗng; một chuyến; ba chuyến cùng giá khác giờ; ba chuyến cùng điểm khác giá. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `by_price` và `by_rating` trong `sap_xep_chuyen.py` đúng đặc tả, dùng `sorted`. Không đổi tên hàm, tham số; không sửa `codes`.
- Không sửa đoạn chạy thử.
- Chạy `python sap_xep_chuyen.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 4 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex04`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-04 rồi chép các tệp vào kho: `sap_xep_chuyen.py`, `test_sap_xep_chuyen.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `sap_xep_chuyen.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
