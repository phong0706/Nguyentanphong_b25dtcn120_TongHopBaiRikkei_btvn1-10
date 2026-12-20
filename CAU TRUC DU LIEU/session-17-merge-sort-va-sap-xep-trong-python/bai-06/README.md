# Lỗi bảng điện tử gộp lịch nhiều bến của FUTA

### 1. Bối cảnh nghiệp vụ

![Bảng điện tử ở trạm dừng thiếu chuyến của một bến, có ngày làm đổi cả lịch gốc, ngày lễ thì báo lỗi.](minh_hoa.png)

*Bảng điện tử ở trạm dừng thiếu chuyến của một bến, có ngày làm đổi cả lịch gốc, ngày lễ thì báo lỗi.*

Bạn là kỹ sư phần mềm trong nhóm điều độ của FUTA Bus Lines (xe Phương Trang).

Tuyến TP.HCM – Cần Thơ xuất phát từ nhiều bến: Bến xe Miền Đông, Bến xe Miền Tây, văn phòng An Sương... Mỗi bến gửi list giờ khởi hành trong ngày, **đã xếp tăng dần**. Bảng điện tử ở trạm dừng chân phải hiện **một list chung** tăng dần. Số bến thay đổi theo ngày: ngày thường ba bến, có ngày chỉ một bến hoạt động, ngày nghỉ lễ thì không bến nào chạy (list các bến rỗng).

Nhóm viết `merge_all(schedules)`, dùng lại `merge` (có sẵn, Lesson 01): trộn lần lượt từng bến vào kết quả. Đặc tả:

- Đầu vào: `schedules` là list các list giờ đã xếp; có thể rỗng; mỗi list giờ cũng có thể rỗng.
- Đầu ra: **list mới** gồm mọi chuyến của mọi bến, tăng dần. Không sửa list của bến nào: bảng điện tử sau đó còn **thêm chuyến tăng cường** vào list nhận được, và việc này không được làm đổi lịch gốc của bến.

Kịch bản kiểm tra (đoạn cuối tệp): ngày thường ba bến; ngày chỉ một bến, bảng điện tử thêm chuyến 21:00 vào list nhận được rồi in lịch gốc của bến; ngày nghỉ lễ.

Kết quả đúng cần hiển thị:

```plaintext
Ba bến: ['05:30', '06:00', '07:00', '09:15', '10:30', '13:00', '22:00', '23:00']
Một bến, sau khi bảng thêm chuyến: ['08:00', '20:00']
Ngày nghỉ lễ: []
```

### 2. Vấn đề hiện tại

Bộ phận điều độ phản ánh:

- Ngày thường, bảng điện tử thiếu toàn bộ chuyến của bến cuối cùng trong danh sách (An Sương).
- Ngày chỉ một bến, sau khi bảng thêm chuyến tăng cường, lịch gốc của bến cũng có chuyến 21:00, dù bến không chạy chuyến đó.
- Ngày nghỉ lễ, màn hình điều độ báo lỗi và dừng.

Nhắc lại kiến thức (Lesson 01, Lesson 02):

- `merge` trả list mới và không sửa hai list vào.
- Gán `result = schedules[0]` không tạo bản sao: hai tên cùng trỏ tới một list.
- Một hàm hứa "trả list mới" phải giữ lời ở **mọi** trường hợp, kể cả trường hợp chỉ có một phần tử; luôn thử cả đầu vào rỗng.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `lich_nhieu_ben.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def merge(left, right):
    """Có sẵn. Trộn hai list đã xếp tăng dần thành list mới đã xếp (Lesson 01, đã kiểm thử)."""
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_all(schedules):
    # Trộn mọi list giờ đã xếp trong schedules thành một list mới đã xếp.
    result = schedules[0]
    for k in range(1, len(schedules) - 1):
        result = merge(result, schedules[k])
    return result


if __name__ == "__main__":
    mien_dong = ["05:30", "09:15", "22:00"]
    mien_tay = ["06:00", "13:00"]
    an_suong = ["07:00", "10:30", "23:00"]
    print("Ba bến:", merge_all([mien_dong, mien_tay, an_suong]))
    only = ["08:00", "20:00"]
    board = merge_all([only])
    board.append("21:00")  # bảng điện tử thêm chuyến tăng cường
    print("Một bến, sau khi bảng thêm chuyến:", only)
    print("Ngày nghỉ lễ:", merge_all([]))
```

Kết quả hiển thị trên Console:

```plaintext
Ba bến: ['05:30', '06:00', '09:15', '13:00', '22:00']
Một bến, sau khi bảng thêm chuyến: ['08:00', '20:00', '21:00']
Traceback (most recent call last):
  ...
    result = schedules[0]
IndexError: list index out of range
```

Đối chiếu với kết quả đúng: dòng đầu thiếu 07:00, 10:30, 23:00 của bến cuối; dòng hai cho thấy lịch gốc của bến bị thêm 21:00; dòng cuối làm chương trình dừng với `IndexError`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại với ba bến: ghi `k` của từng vòng, hai list đem trộn và `result` sau mỗi vòng. Bến nào không bao giờ được trộn và vì sao?
- Với `range(1, len(schedules) - 1)`, liệt kê các giá trị `k` khi có 1, 2, 3 và 4 bến.
- Vì sao lịch gốc của bến bị thêm 21:00 khi chỉ có một bến, mà không bị khi có từ hai bến trở lên?
- Dòng nào gây `IndexError` ngày nghỉ lễ? Chọn giá trị khởi đầu nào cho `result` để cả ba lỗi cùng biến mất? Giải thích.
- Sau khi sửa, với ba bến của kịch bản, ghi các lần gọi `merge` và số phép so sánh của từng lần.
- Với k bến, mỗi bến m chuyến, cách trộn lần lượt tốn bao nhiêu phép so sánh nhiều nhất? Tính cho k = 3, m = 50 và k = 30, m = 50.
- Nếu thay toàn bộ hàm bằng nối mọi list rồi gọi Merge sort, độ phức tạp là bao nhiêu? Khi nào cách đó tốt hơn trộn lần lượt?
- Ghi bốn bộ dữ liệu thử: không bến; một bến; hai bến; có bến rỗng ở giữa. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `merge_all` trong `lich_nhieu_ben.py` đúng đặc tả, dùng `merge` có sẵn. Không đổi tên hàm, tham số; không sửa `merge`; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python lich_nhieu_ben.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 6 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex06`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-06 rồi chép các tệp vào kho: `lich_nhieu_ben.py`, `test_lich_nhieu_ben.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `lich_nhieu_ben.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
