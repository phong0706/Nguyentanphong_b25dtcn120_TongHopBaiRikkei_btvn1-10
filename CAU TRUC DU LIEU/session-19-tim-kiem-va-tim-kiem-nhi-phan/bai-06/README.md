# Lỗi báo cáo số đơn theo khung giờ đếm trùng ở bưu cục GHN

### 1. Bối cảnh nghiệp vụ

![Cộng các khung giờ ra nhiều đơn hơn thực tế; đơn tạo đúng 08:00 bị đếm hai lần.](minh_hoa.png)

*Cộng các khung giờ ra nhiều đơn hơn thực tế; đơn tạo đúng 08:00 bị đếm hai lần.*

Bạn là kỹ sư phần mềm trong nhóm báo cáo vận hành của Giao Hàng Nhanh (GHN).

Bưu cục Thủ Đức nhận đơn từ hai kho của một sàn thương mại điện tử. Mỗi kho gửi list **giờ tạo đơn** trong buổi sáng dạng `"HH:MM"` (hai chữ số giờ, hai chữ số phút), **mỗi list đã xếp tăng dần**. Trưởng bưu cục cần báo cáo **số đơn theo khung giờ** để xếp ca lấy hàng.

Quy ước khung giờ: khung `[start, end)` **gồm** giờ bắt đầu, **không gồm** giờ kết thúc. Đơn tạo đúng 08:00 thuộc khung 08:00 – 10:00, không thuộc khung 07:00 – 08:00. Nhờ vậy các khung liền nhau không đếm trùng, và cộng các khung phủ cả buổi phải bằng tổng số đơn.

Nhóm viết hai hàm, dùng module `bisect` (Lesson 04):

- `load_times(kho_a, kho_b)`: trả **list mới** gồm mọi giờ của hai kho, **xếp tăng dần**; không sửa hai list vào.
- `count_in_window(times, start, end)`: `times` đã xếp tăng dần; trả số đơn trong khung. Khung có `start > end` trả thông báo đúng từng chữ, ví dụ `Khung giờ không hợp lệ: 10:00 - 08:00`. Giải thuật: số đơn có giờ nhỏ hơn `end` trừ số đơn có giờ nhỏ hơn `start`; "số phần tử nhỏ hơn x" chính là vị trí chèn của `x` trước mọi phần tử bằng nó.

Kịch bản kiểm tra (đoạn cuối tệp): mỗi kho 5 đơn, có giờ trùng nhau (08:00, 10:00); in list đã gộp, số đơn của ba khung 07:00 – 08:00, 08:00 – 10:00, 10:00 – 12:00, tổng ba khung so với tổng số đơn, và một khung sai.

Kết quả đúng cần hiển thị:

```plaintext
Giờ tạo đơn: ['07:05', '07:30', '07:40', '08:00', '08:00', '08:45', '09:15', '10:00', '10:00', '11:20']
07:00 - 08:00 : 3 đơn
08:00 - 10:00 : 4 đơn
10:00 - 12:00 : 3 đơn
Cộng ba khung: 10 / 10
Khung giờ không hợp lệ: 10:00 - 08:00
```

### 2. Vấn đề hiện tại

Trưởng bưu cục phản ánh:

- Cộng ba khung giờ của báo cáo ra nhiều hơn tổng số đơn thật, có hôm chênh 4 đơn, nên ca lấy hàng bị xếp thừa người.
- Các đơn tạo đúng 08:00 và 10:00 bị đếm ở cả khung trước lẫn khung sau.
- Số liệu của khung 07:00 – 08:00 lúc đúng lúc sai tùy kho nào gửi trước; ngày chỉ có một kho gửi đơn thì báo cáo luôn đúng.

Nhắc lại kiến thức (Lesson 01, Lesson 04):

- `bisect_left(a, x)` là số phần tử **nhỏ hơn** `x`; `bisect_right(a, x)` là số phần tử **nhỏ hơn hoặc bằng** `x`. Chọn hàm theo việc giá trị bằng biên được đếm hay không.
- Mọi hàm của module `bisect` dựa trên tìm kiếm nhị phân nên chỉ đúng khi list **tăng dần**; nối hai list đã xếp chưa chắc cho list đã xếp.
- Kiểm thử bằng một **bất biến của dữ liệu**: các khung liền nhau phủ cả buổi thì tổng số đơn phải bằng độ dài list.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `dem_don_khung_gio.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
from bisect import bisect_left, bisect_right


def load_times(kho_a, kho_b):
    # Gộp hai list giờ tạo đơn (mỗi list đã xếp tăng dần).
    return kho_a + kho_b


def count_in_window(times, start, end):
    # Số đơn có giờ tạo trong khung [start, end): gồm start, không gồm end.
    if start > end:
        return f"Khung giờ không hợp lệ: {start} - {end}"
    return bisect_right(times, end) - bisect_left(times, start)


if __name__ == "__main__":
    kho_a = ["07:05", "07:40", "08:00", "09:15", "10:00"]
    kho_b = ["07:30", "08:00", "08:45", "10:00", "11:20"]
    times = load_times(kho_a, kho_b)
    print("Giờ tạo đơn:", times)
    total = 0
    for start, end in [("07:00", "08:00"), ("08:00", "10:00"), ("10:00", "12:00")]:
        count = count_in_window(times, start, end)
        total += count
        print(start, "-", end, ":", count, "đơn")
    print("Cộng ba khung:", total, "/", len(times))
    print(count_in_window(times, "10:00", "08:00"))
```

Kết quả hiển thị trên Console:

```plaintext
Giờ tạo đơn: ['07:05', '07:40', '08:00', '09:15', '10:00', '07:30', '08:00', '08:45', '10:00', '11:20']
07:00 - 08:00 : 7 đơn
08:00 - 10:00 : 3 đơn
10:00 - 12:00 : 2 đơn
Cộng ba khung: 12 / 10
Khung giờ không hợp lệ: 10:00 - 08:00
```

Đối chiếu với kết quả đúng: list gộp không tăng dần; khung đầu đếm 7 đơn thay vì 3, hai khung sau đếm thiếu, tổng ba khung là 12, lớn hơn 10 đơn thật. Hai list đầu vào đã xếp tăng dần và đúng định dạng, nên lỗi nằm trong hai hàm.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Ghi list `times` mà `load_times` của mã hiện tại trả về; chỉ ra cặp phần tử liền kề đầu tiên vi phạm thứ tự tăng dần.
- Tính tay `bisect_left(times, "08:00")` trên list đó và trên list đã xếp đúng; giải thích vì sao vị trí chèn trên list chưa xếp không còn là "số đơn trước 08:00".
- Vì sao ngày chỉ có một kho gửi đơn thì báo cáo luôn đúng về mặt thứ tự?
- Sau khi sửa `load_times`, chạy lại kịch bản: tổng ba khung vẫn khác tổng số đơn. Dòng nào gây ra? Lập bảng `bisect_left` và `bisect_right` của `"08:00"`, `"10:00"`, `"12:00"`.
- Giải thích vì sao quy ước `[start, end)` cần `bisect_left` cho cả hai biên. Nếu quy ước đổi thành `[start, end]` thì dùng hàm nào?
- Ngoài `sorted`, có thể gộp hai list đã xếp bằng hàm `merge` của Session 17. So sánh độ phức tạp hai cách.
- Độ phức tạp thời gian của `count_in_window` theo n đơn.
- Ghi năm bộ dữ liệu thử: khung rỗng `[08:00, 08:00)`; khung sai; list rỗng; hai khung liền nhau phủ cả buổi; giờ trùng đúng biên. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `load_times` và `count_in_window` trong `dem_don_khung_gio.py` đúng đặc tả. Không đổi tên hàm, tham số, thông báo; không dùng vòng lặp đếm từng đơn trong `count_in_window`.
- Không sửa đoạn chạy thử.
- Chạy `python dem_don_khung_gio.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex06`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-06 rồi chép các tệp vào kho: `dem_don_khung_gio.py`, `test_dem_don_khung_gio.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `dem_don_khung_gio.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
