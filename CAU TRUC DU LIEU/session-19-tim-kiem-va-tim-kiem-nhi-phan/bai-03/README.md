# Lỗi màn hình "Đơn ưu tiên" của khách VIP ở GHN

### 1. Bối cảnh nghiệp vụ

![Màn hình đơn ưu tiên báo IndexError, ngày chạy được thì khách VIP có số nhỏ nhất không được giao trước.](minh_hoa.png)

*Màn hình đơn ưu tiên báo IndexError, ngày chạy được thì khách VIP có số nhỏ nhất không được giao trước.*

Bạn là kỹ sư phần mềm trong nhóm chăm sóc khách hàng của Giao Hàng Nhanh (GHN).

Khách hàng thân thiết (VIP) được giao trước trong ngày. Bộ phận chăm sóc khách hàng gửi list **số điện thoại VIP**, mỗi số 10 chữ số, **đã xếp tăng dần**. Mỗi sáng, hệ thống điều phối duyệt list đơn của bưu cục, đơn nào có số điện thoại người nhận nằm trong list VIP thì đưa vào nhóm **"Đơn ưu tiên"**, giữ thứ tự đơn ban đầu.

Nhóm viết hai hàm:

- `find_phone(phones, phone)`: tìm nhị phân như Lesson 02, trả **vị trí** của số trong list VIP hoặc `None`. Giải thuật: B1 `lo = 0`, `hi = len(phones) - 1`; B2 `lo > hi` thì trả `None`; B3 tính `mid`, `phones[mid] == phone` thì trả `mid`; B4 `phones[mid] < phone` thì `lo = mid + 1`, ngược lại `hi = mid - 1`, quay lại B2.
- `priority_orders(orders, vip_phones)`: `orders` là list tuple `(mã đơn, số điện thoại)`; trả list mã đơn của khách VIP, theo thứ tự trong `orders`. List VIP rỗng (ngày đầu chương trình) thì không có đơn ưu tiên.

Kịch bản kiểm tra (đoạn cuối tệp): 4 số VIP; 5 đơn, trong đó đơn `GH10047` của khách có số lớn hơn mọi số VIP, đơn `GH10113` có số nhỏ hơn mọi số VIP. In list đơn ưu tiên, tra số `0999999999`, và chạy với list VIP rỗng.

Kết quả đúng cần hiển thị:

```plaintext
Đơn ưu tiên: ['GH10021', 'GH10052', 'GH10088']
Tra 0999999999: None
Ngày chưa có khách VIP: []
```

### 2. Vấn đề hiện tại

Bộ phận điều phối phản ánh:

- Nhiều sáng, màn hình "Đơn ưu tiên" không hiện gì mà báo lỗi `IndexError`; ngày có lỗi luôn có đơn của khách số điện thoại lớn hơn mọi số VIP.
- Những ngày màn hình chạy được, khách `0901112233` (số nhỏ nhất trong list VIP, đơn của chị Hạnh ở Thủ Đức) không bao giờ được giao trước, trong khi ba khách VIP còn lại vẫn được ưu tiên.
- Ngày đầu chương trình, list VIP rỗng, màn hình cũng báo lỗi.

Nhắc lại kiến thức (Lesson 02, Lesson 03):

- Câu hỏi 1 khi soát lỗi: `lo`, `hi`, `mid` còn nằm trong `0` đến `len(a) - 1` không? Trả lời "không" thì gặp `IndexError`.
- Hàm trả **vị trí** hoặc `None`; vị trí `0` là tìm thấy. Trong Python, `0` và `None` đều bị coi là sai trong lệnh `if`, nên phải so với `None` một cách tường minh.
- Kiểm thử ở biên: list rỗng, số nhỏ hơn mọi phần tử, số lớn hơn mọi phần tử, phần tử đầu, phần tử cuối.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `tra_khach_hang.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def find_phone(phones, phone):
    # Tìm nhị phân phone trong list số điện thoại đã xếp tăng dần; trả vị trí hoặc None.
    lo = 0
    hi = len(phones)
    while lo <= hi:
        mid = (lo + hi) // 2
        if phones[mid] == phone:
            return mid
        elif phones[mid] < phone:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def priority_orders(orders, vip_phones):
    # Trả list mã đơn (theo thứ tự trong orders) của khách có số trong vip_phones.
    result = []
    for code, phone in orders:
        if find_phone(vip_phones, phone):
            result.append(code)
    return result


if __name__ == "__main__":
    vip = ["0901112233", "0912345678", "0938765432", "0977001122"]
    orders = [("GH10021", "0901112233"), ("GH10047", "0988888888"), ("GH10052", "0977001122"),
              ("GH10088", "0912345678"), ("GH10113", "0800000000")]
    print("Đơn ưu tiên:", priority_orders(orders, vip))
    print("Tra 0999999999:", find_phone(vip, "0999999999"))
    print("Ngày chưa có khách VIP:", priority_orders(orders, []))
```

Kết quả hiển thị trên Console:

```plaintext
Traceback (most recent call last):
  ...
    if phones[mid] == phone:
IndexError: list index out of range
```

Chương trình dừng ngay trong lần gọi `priority_orders` đầu tiên, khi duyệt tới đơn `GH10047`, nên chưa in được dòng nào. Lỗi thứ hai (khách VIP ở vị trí 0 không được ưu tiên) bị lỗi này che khuất; nó sẽ lộ ra sau khi sửa lỗi đầu tiên.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `find_phone(vip, "0988888888")` của mã hiện tại: ghi từng vòng `lo`, `hi`, `mid` và chỉ ra vòng báo `IndexError`.
- Dòng nào gây lỗi? Theo ba câu hỏi soát lỗi của Lesson 03, câu nào trả lời "không" và từ vòng nào? Vì sao tra số có trong list không bị lỗi?
- Chạy tay `find_phone([], "0901112233")` của mã hiện tại: vì sao list rỗng cũng báo lỗi?
- Sau khi sửa dòng khởi tạo, chạy lại kịch bản: list đơn ưu tiên in ra là gì? Đơn nào bị thiếu?
- Dòng nào làm đơn của khách `0901112233` bị bỏ? Giải thích bằng giá trị `find_phone` trả về và cách lệnh `if` xử lý giá trị đó.
- Viết lại điều kiện cho đúng. Vì sao `if find_phone(...) >= 0` cũng sai?
- Độ phức tạp thời gian của `priority_orders` với m đơn và n số VIP; so với dùng tìm tuần tự cho mỗi đơn.
- Ghi năm bộ dữ liệu thử: list VIP rỗng; số nhỏ hơn mọi số VIP; số lớn hơn mọi số VIP; số ở vị trí 0; số ở vị trí cuối. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `find_phone` và `priority_orders` trong `tra_khach_hang.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng `in`, `index()`, module `bisect`.
- Không sửa đoạn chạy thử.
- Chạy `python tra_khach_hang.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex03`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-03 rồi chép các tệp vào kho: `tra_khach_hang.py`, `test_tra_khach_hang.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `tra_khach_hang.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
