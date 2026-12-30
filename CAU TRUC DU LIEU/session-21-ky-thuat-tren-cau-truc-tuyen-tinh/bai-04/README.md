# Lỗi báo giá kỳ lưu trú theo giá từng đêm trên iVIVU

### 1. Bối cảnh nghiệp vụ

![Khách nhận ngày 2, trả ngày 5 được báo 4 đêm với số tiền sai; đặt cả tuần thì trang báo giá trắng.](minh_hoa.png)

*Khách nhận ngày 2, trả ngày 5 được báo 4 đêm với số tiền sai; đặt cả tuần thì trang báo giá trắng.*

Bạn là kỹ sư phần mềm trong nhóm báo giá của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Giá phòng thay đổi theo từng đêm (cuối tuần đắt hơn). Khách sạn gửi list `nightly`: `nightly[d]` là giá (nghìn đồng) của **đêm thứ d**, tính từ 0. Khách chọn ngày nhận phòng `checkin` và ngày trả phòng `checkout`; khách ở các đêm `checkin`, `checkin + 1`, ..., `checkout - 1`. **Đêm của ngày trả phòng không tính**, giống phép cắt `nightly[checkin:checkout]`.

Trang tìm kiếm phải báo giá cho hàng nghìn cặp ngày mỗi giây, nên nhóm dùng **mảng cộng dồn** của Lesson 04: dựng một lần, mỗi lần báo giá chỉ còn một phép trừ. Đặc tả:

- `build_prefix(nightly)`: trả list dài `len(nightly) + 1`, `prefix[0] = 0`, `prefix[k]` là tổng giá của k đêm đầu.
- `stay_total(prefix, checkin, checkout)`: trả `prefix[checkout] - prefix[checkin]`, với `0 <= checkin < checkout <= số đêm`.
- `report(nightly, checkin, checkout)`: dòng báo giá gồm **số đêm** (`checkout - checkin`) và tổng tiền.

Kịch bản kiểm tra (đoạn cuối tệp): một tuần có giá `[800, 800, 950, 1200, 1200, 800, 750]` (đêm 3 và 4 là cuối tuần); khách nhận ngày 2 trả ngày 5; nhận 5 trả 6 (một đêm); nhận 0 trả 1 (đêm đầu tiên); nhận 0 trả 7 (cả tuần).

Kết quả đúng cần hiển thị:

```plaintext
Nhận 2, trả 5: 3 đêm, 3350 nghìn đồng
Nhận 5, trả 6: 1 đêm, 800 nghìn đồng
Nhận 0, trả 1: 1 đêm, 800 nghìn đồng
Nhận 0, trả 7: 7 đêm, 6500 nghìn đồng
```

### 2. Vấn đề hiện tại

Bộ phận chăm sóc khách hàng phản ánh:

- Khách nhận ngày 2, trả ngày 5 được báo 4 đêm, 3.200 nghìn đồng; khách sạn tính đúng là 3 đêm, 3.350 nghìn đồng, nên hai bên lệch tiền khi nhận phòng.
- Khách ở một đêm (nhận 5, trả 6) được báo 2 đêm, 750 nghìn đồng: sai cả số đêm lẫn số tiền.
- Khách đặt cả tuần (nhận 0, trả 7) thì trang báo giá trắng, nhật ký có `IndexError`.
- Riêng khách nhận 0 trả 1 được báo đúng 800 nghìn đồng, nên đợt kiểm thử chỉ thử trường hợp này đã không thấy lỗi.

Nhắc lại kiến thức (Lesson 04):

- Mảng cộng dồn bắt đầu bằng 0 (tổng của 0 phần tử) và dài hơn dãy gốc một phần tử; nhờ đó `prefix[k]` đúng là tổng k phần tử đầu.
- Tổng `a[lo:hi]` là `prefix[hi] - prefix[lo]`; vị trí `hi` không được tính; số phần tử của đoạn là `hi - lo`.
- Một ví dụ đúng do may mắn không chứng minh hàm đúng: đối chiếu với cách cộng trực tiếp trên nhiều đoạn.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `tien_luu_tru.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def build_prefix(nightly):
    # Mảng cộng dồn: prefix[k] = tổng giá k đêm đầu.
    prefix = []
    total = 0
    for price in nightly:
        total += price
        prefix.append(total)
    return prefix


def stay_total(prefix, checkin, checkout):
    # Tổng giá các đêm từ checkin đến trước checkout (đêm trả phòng không tính).
    return prefix[checkout] - prefix[checkin]


def report(nightly, checkin, checkout):
    # Dòng báo giá cho khách: số đêm và tổng tiền.
    prefix = build_prefix(nightly)
    nights = checkout - checkin + 1
    return f"Nhận {checkin}, trả {checkout}: {nights} đêm, {stay_total(prefix, checkin, checkout)} nghìn đồng"


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750]
    for checkin, checkout in [(2, 5), (5, 6), (0, 1), (0, 7)]:
        print(report(nightly, checkin, checkout))
```

Kết quả hiển thị trên Console:

```plaintext
Nhận 2, trả 5: 4 đêm, 3200 nghìn đồng
Nhận 5, trả 6: 2 đêm, 750 nghìn đồng
Nhận 0, trả 1: 2 đêm, 800 nghìn đồng
Traceback (most recent call last):
  ...
    return prefix[checkout] - prefix[checkin]
IndexError: list index out of range
```

Đối chiếu với kết quả đúng: số đêm của mọi dòng thừa một; tổng tiền của hai dòng đầu sai; dòng thứ ba đúng tiền do đêm 0 và đêm 1 cùng giá 800; dòng cả tuần làm chương trình dừng. Giá từng đêm không đổi, nên lỗi nằm trong ba hàm của tệp.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- In `build_prefix` của mã hiện tại với tuần mẫu và so với mảng đúng `[0, 800, 1600, 2550, 3750, 4950, 5750, 6500]`: hai mảng khác nhau ở đâu?
- Với mảng hiện tại, `stay_total(prefix, 2, 5)` thực chất cộng những đêm nào? Vì sao ra 3.200?
- Vì sao nhận 0 trả 7 gây `IndexError`, còn nhận 0 trả 1 lại ra đúng 800? Nếu đêm 1 có giá 950 thì dòng đó in gì?
- Dòng nào làm số đêm thừa một? Khách nhận 2 trả 5 ở những đêm nào?
- Sau khi sửa, chạy tay `stay_total(prefix, 5, 6)` và `stay_total(prefix, 0, 7)`: ghi hai phần tử được trừ.
- Một năm 365 đêm, 10.000 lượt báo giá: cộng lại từ đầu mỗi lượt cần khoảng bao nhiêu phép cộng (trường hợp xấu nhất)? Dùng mảng cộng dồn thì sao?
- Độ phức tạp của `build_prefix` và của `stay_total`; bộ nhớ phụ của mảng cộng dồn.
- Ghi năm bộ dữ liệu thử: một đêm đầu tuần; một đêm cuối tuần; cả tuần; đêm cuối cùng (nhận 6 trả 7); hai đêm khác giá. Kèm kết quả mong đợi (cộng tay) và kết quả chạy thật.

**(2) Sửa lỗi**

- Sửa ba hàm trong `tien_luu_tru.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi báo giá; `stay_total` vẫn chỉ là một phép trừ, không dùng `sum()` hay vòng lặp.
- Không sửa đoạn chạy thử.
- Chạy `python tien_luu_tru.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex04`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-04 rồi chép các tệp vào kho: `tien_luu_tru.py`, `test_tien_luu_tru.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `tien_luu_tru.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
