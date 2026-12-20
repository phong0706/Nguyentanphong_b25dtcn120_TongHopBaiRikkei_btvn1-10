# Lỗi thứ tự gọi khách lên xe từ hai nguồn bán vé của FUTA

### 1. Bối cảnh nghiệp vụ

![Phụ xe gọi khách theo thứ tự đặt vé nhưng khách ứng dụng phải chờ, một khách bị bỏ lại bến và báo cáo đối soát về 0.](minh_hoa.png)

*Phụ xe gọi khách theo thứ tự đặt vé nhưng khách ứng dụng phải chờ, một khách bị bỏ lại bến và báo cáo đối soát về 0.*

Bạn là kỹ sư phần mềm trong nhóm vận hành bến của FUTA Bus Lines (xe Phương Trang).

Mỗi chuyến bán vé qua hai nguồn: **ứng dụng** và **quầy vé** ở bến. Mỗi nguồn trả về list tuple `(giờ đặt vé, mã vé)`, **đã xếp theo giờ đặt** (giờ dạng `"HH:MM"`). Trước giờ khởi hành, phụ xe gọi khách lên xe theo **thứ tự đặt vé**: ai đặt sớm lên trước. Quy định của hãng: **cùng giờ đặt thì khách mua qua ứng dụng lên trước** (khách ứng dụng đã chọn ghế, cần ổn định chỗ trước). Mã vé là chuỗi do hệ thống sinh, không mang ý nghĩa thứ tự.

Nhóm viết `boarding_order(app, counter)` dựa trên hàm trộn (Lesson 01):

- Đầu vào: hai list `(giờ đặt, mã vé)` đã xếp theo giờ đặt, có thể rỗng.
- Đầu ra: list **mã vé** theo thứ tự lên xe.
- Không sửa hai list vào: sau khi gọi, hệ thống đối soát còn đếm số vé của từng nguồn để chia hoa hồng cho quầy.

Kịch bản kiểm tra (đoạn cuối tệp): ứng dụng bán V512 (07:05), V430 (07:20), V601 (08:00); quầy bán V108 (07:05), V220 (07:40), V305 (09:10). In thứ tự lên xe, số khách và số vé của từng nguồn.

Kết quả đúng cần hiển thị:

```plaintext
Thứ tự lên xe: V512, V108, V430, V220, V601, V305
Số khách: 6
Vé bán qua ứng dụng: 3 | Vé bán tại quầy: 3
```

### 2. Vấn đề hiện tại

Phụ xe và bộ phận đối soát phản ánh:

- Khách V512 đặt qua ứng dụng lúc 07:05 phải đứng chờ sau khách V108 mua tại quầy cùng giờ.
- Danh sách lên xe thiếu khách: chuyến bán 6 vé mà phụ xe chỉ gọi 5 người, khách V305 bị bỏ lại bến.
- Báo cáo đối soát ghi ứng dụng bán 0 vé, quầy bán 1 vé, trong khi mỗi nguồn bán 3 vé.

Nhắc lại kiến thức (Lesson 01, Lesson 04):

- Trộn hai list đã xếp: so hai phần tử đầu **theo đúng tiêu chí**, lấy bên nhỏ hơn, dời chỉ số bên đó; khi một bên hết thì nối phần còn lại của **cả hai** bên.
- Python so hai tuple từ phần đầu; phần đầu bằng nhau thì **so tiếp phần sau**.
- Hàm trộn dùng chỉ số và tạo list mới; không rút phần tử khỏi list vào.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `len_xe.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def boarding_order(app, counter):
    # Trộn hai list (giờ đặt, mã vé) đã xếp theo giờ; trả list mã vé.
    # Cùng giờ đặt thì vé bán qua ứng dụng lên xe trước.
    result = []
    while app and counter:
        if app[0] <= counter[0]:
            result.append(app.pop(0)[1])
        else:
            result.append(counter.pop(0)[1])
    for time, code in app:
        result.append(code)
    for time, code in app:
        result.append(code)
    return result


if __name__ == "__main__":
    # (giờ đặt vé, mã vé), mỗi nguồn đã xếp theo giờ đặt
    app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]
    counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]
    order = boarding_order(app, counter)
    print("Thứ tự lên xe:", ", ".join(order))
    print("Số khách:", len(order))
    print("Vé bán qua ứng dụng:", len(app), "| Vé bán tại quầy:", len(counter))
```

Kết quả hiển thị trên Console:

```plaintext
Thứ tự lên xe: V108, V512, V430, V220, V601
Số khách: 5
Vé bán qua ứng dụng: 0 | Vé bán tại quầy: 1
```

Đối chiếu với kết quả đúng: V108 đứng trước V512 dù cùng giờ; chỉ có 5 khách, thiếu V305; dòng cuối cho thấy hai list vào đã bị rút phần tử: ứng dụng còn 0, quầy còn 1.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại trên kịch bản: mỗi vòng ghi `app`, `counter` (còn lại), cặp được so sánh và `result`; ghi hai vòng `for` cuối.
- Vì sao V108 lên trước V512? Điều kiện `app[0] <= counter[0]` so những gì khi giờ đặt bằng nhau? Sửa để chỉ so giờ đặt.
- Dòng nào làm V305 bị bỏ lại? Vì sao lỗi này không lộ ra khi quầy hết vé trước ứng dụng?
- Vì sao dòng in cuối ra 0 và 1, và vì sao vé còn lại ở quầy lại đúng là V305? Viết lại vòng lặp bằng hai chỉ số `i`, `j`; vì sao cách dùng `pop(0)` còn chậm (mỗi lần `pop(0)` tốn bao nhiêu bước với list dài n)?
- Mỗi lỗi ứng với bước nào (B1 đến B5) của giải thuật trộn?
- Sau khi sửa, hàm thực hiện bao nhiêu phép so sánh giờ đặt trên kịch bản? Độ phức tạp thời gian theo số vé hai nguồn?
- Nếu quy định đổi thành "cùng giờ thì khách quầy lên trước", cần sửa đúng một ký tự nào?
- Ghi bốn bộ dữ liệu thử: một nguồn rỗng; cùng giờ ở đầu hai list; quầy còn nhiều vé khi ứng dụng hết; ứng dụng còn nhiều vé khi quầy hết. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `boarding_order` trong `len_xe.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python len_xe.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 6 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex05`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-05 rồi chép các tệp vào kho: `len_xe.py`, `test_len_xe.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `len_xe.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
