# Lỗi màn hình "Tất cả chuyến" gộp lịch hai nơi xuất phát của FUTA

### 1. Bối cảnh nghiệp vụ

![Khách mở "Tất cả chuyến" thì thấy 06:00 lặp ba lần và mất chuyến đêm 22:00; kỹ sư phải xem hàm trộn hai lịch.](minh_hoa.png)

*Khách mở "Tất cả chuyến" thì thấy 06:00 lặp ba lần và mất chuyến đêm 22:00; kỹ sư phải xem hàm trộn hai lịch.*

Bạn là kỹ sư phần mềm trong nhóm ứng dụng đặt vé của FUTA Bus Lines (xe Phương Trang), hãng xe khách liên tỉnh.

Tuyến TP.HCM – Đà Lạt có chuyến xuất phát từ hai nơi: **Bến xe Miền Đông** và **văn phòng Quận 1**. Hệ thống điều độ của mỗi nơi trả về list giờ khởi hành trong ngày, **đã xếp tăng dần**, dạng chuỗi `"HH:MM"` (hai chữ số giờ, hai chữ số phút, nên so sánh chuỗi cho đúng thứ tự thời gian). Màn hình **"Tất cả chuyến"** của ứng dụng phải gộp hai list thành một list tăng dần để khách chọn giờ đi.

Hai list đã xếp sẵn nên nhóm không xếp lại từ đầu mà dùng hàm `merge(left, right)` (Lesson 01), theo đặc tả:

- Đầu vào: hai list giờ đã xếp tăng dần, có thể rỗng, có thể có giờ trùng nhau.
- Đầu ra: **list mới** chứa mọi chuyến của cả hai list, tăng dần; không sửa hai list vào. Cùng giờ thì chuyến của `left` (Bến xe Miền Đông) đứng trước.
- Giải thuật: B1 tạo kết quả rỗng, đánh dấu đầu hai list; B2 một list đã lấy hết thì sang B5; B3 so hai phần tử đầu phần chưa lấy, đưa phần tử nhỏ hơn vào cuối kết quả, bằng nhau lấy bên trái; B4 dời dấu của list vừa lấy sang phải một vị trí, quay lại B2; B5 nối phần chưa lấy của **cả hai** list vào cuối kết quả.

Kịch bản kiểm tra (đoạn cuối tệp): Bến xe Miền Đông có chuyến 05:30, 07:00, 09:15, 13:00; văn phòng Quận 1 có 06:00, 07:00, 10:30, 22:00. In hai list gốc, list gộp và số chuyến.

Kết quả đúng cần hiển thị:

```plaintext
Bến xe Miền Đông: ['05:30', '07:00', '09:15', '13:00']
Văn phòng Quận 1: ['06:00', '07:00', '10:30', '22:00']
Tất cả chuyến: ['05:30', '06:00', '07:00', '07:00', '09:15', '10:30', '13:00', '22:00']
Số chuyến: 8
```

### 2. Vấn đề hiện tại

Khách hàng và nhân viên bến xe phản ánh:

- Màn hình "Tất cả chuyến" mất chuyến 22:00, chuyến đêm đông khách nhất.
- Chuyến 06:00 của Quận 1 hiện liền ba lần, trong khi chuyến 07:00 và 09:15 của Miền Đông biến mất.
- Đợt kiểm thử trước chạy vào ngày văn phòng Quận 1 tạm nghỉ (list của Quận 1 rỗng) và màn hình hiện đúng, nên lỗi lọt ra bản phát hành.

Nhắc lại kiến thức (Lesson 01):

- Lấy phần tử bên nào thì **chỉ dời chỉ số bên đó**.
- Khi một bên hết, phần còn lại của bên kia vẫn tăng dần và không nhỏ hơn số đã lấy, nên được **nối thẳng** vào cuối; không biết trước bên nào hết trước.
- Thử hàm trộn với dữ liệu để **cả hai nhánh** `if`, `else` đều chạy, và đếm đủ số phần tử của kết quả.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `gop_lich.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def merge(left, right):
    # Trộn hai list giờ khởi hành đã xếp tăng dần thành list mới đã xếp.
    # Cùng giờ thì chuyến của left (Bến xe Miền Đông) đứng trước.
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            i += 1
    result.extend(left[i:])
    return result


if __name__ == "__main__":
    mien_dong = ["05:30", "07:00", "09:15", "13:00"]
    quan_1 = ["06:00", "07:00", "10:30", "22:00"]
    all_trips = merge(mien_dong, quan_1)
    print("Bến xe Miền Đông:", mien_dong)
    print("Văn phòng Quận 1:", quan_1)
    print("Tất cả chuyến:", all_trips)
    print("Số chuyến:", len(all_trips))
```

Kết quả hiển thị trên Console:

```plaintext
Bến xe Miền Đông: ['05:30', '07:00', '09:15', '13:00']
Văn phòng Quận 1: ['06:00', '07:00', '10:30', '22:00']
Tất cả chuyến: ['05:30', '06:00', '06:00', '06:00']
Số chuyến: 4
```

Đối chiếu với kết quả đúng: list gộp chỉ có 4 chuyến thay vì 8, giờ 06:00 lặp ba lần, mất mọi chuyến từ 07:00 trở đi của cả hai nơi, kể cả chuyến 22:00. Hai list gốc không đổi, nên lỗi nằm trong vòng lặp và phần nối đuôi của `merge`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại trên kịch bản: ghi từng vòng `while` gồm `i`, `j`, cặp được so sánh, nhánh chạy (`if` hay `else`) và `result` sau vòng; ghi phần nối đuôi.
- Dòng nào làm 06:00 bị lấy ba lần và 07:00, 09:15 của Miền Đông bị bỏ qua? Lỗi này trái với bước nào của giải thuật?
- Dòng nào làm mất chuyến 22:00? Vì sao chỉ một lệnh `extend` là không đủ dù "thường thì" Miền Đông hết trước?
- Vì sao mã hiện tại cho kết quả đúng khi list của Quận 1 rỗng? Thử thêm trường hợp mọi chuyến của Quận 1 muộn hơn mọi chuyến của Miền Đông: kết quả của mã hiện tại là gì, và lỗi nào lộ ra?
- Sau khi sửa, hàm thực hiện bao nhiêu phép so sánh trên kịch bản? Công thức số phép so sánh nhiều nhất với hai list dài n và m là gì?
- Hai chuyến 07:00: chuyến nào đứng trước trong kết quả và nhờ dấu nào trong điều kiện `if`? Nếu đổi thành `<` thì sao?
- Độ phức tạp thời gian và bộ nhớ phụ của `merge` theo n và m.
- Ghi bốn bộ dữ liệu thử: một list rỗng; cả hai rỗng; bên phải còn nhiều phần tử khi bên trái hết; có giờ trùng. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `merge` trong `gop_lich.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python gop_lich.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex01`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-01 rồi chép các tệp vào kho: `gop_lich.py`, `test_gop_lich.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `gop_lich.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
