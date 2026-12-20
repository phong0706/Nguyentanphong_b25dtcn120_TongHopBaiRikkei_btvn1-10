# Lỗi màn hình "Thứ tự giao" ghép sai mã đơn của Lazada

### 1. Bối cảnh nghiệp vụ

![Màn hình xếp thời gian rất đẹp nhưng shipper lấy nhầm đơn; dữ liệu gốc cũng bị đổi theo.](minh_hoa.png)

*Màn hình xếp thời gian rất đẹp nhưng shipper lấy nhầm đơn; dữ liệu gốc cũng bị đổi theo.*

Bạn là kỹ sư phần mềm trong nhóm điều phối giao hàng của Lazada.

Mỗi điểm giao có màn hình **"Thứ tự giao"**: các đơn đang chờ được xếp theo thời gian giao dự kiến (phút), đơn gần nhất trước. Dữ liệu đến từ hệ thống đơn hàng dưới dạng **hai list song song**: `codes[k]` là mã đơn (ví dụ `LZ501`), `minutes[k]` là thời gian giao dự kiến của **chính đơn đó**. Hai list này còn được màn hình "Đơn theo giờ nhận" dùng tiếp, nên **không được sửa** chúng.

Hai hàm cần có:

- `delivery_board(codes, minutes)`: trả về một cặp **list mới** `(mã, phút)` xếp theo phút tăng dần bằng Selection sort (Lesson 01). Sau khi xếp, mã ở vị trí `k` phải là mã của đơn có thời gian ở vị trí `k`. Không sửa `codes`, `minutes`.
- `summary(codes, minutes)`: trả về dòng `Gần nhất: <mã> (<phút> phút) | Xa nhất: <mã> (<phút> phút)`; không có đơn nào thì trả về `Không có đơn`.

Kịch bản kiểm tra (đoạn cuối tệp): năm đơn `LZ501` đến `LZ505` với thời gian 42, 18, 35, 12, 27 phút. In thứ tự giao, thời gian, dữ liệu gốc sau khi xếp, dòng tóm tắt, rồi dòng tóm tắt khi điểm giao không có đơn nào (đầu ca sáng).

Kết quả đúng cần hiển thị:

```plaintext
Thứ tự giao: ['LZ504', 'LZ502', 'LZ505', 'LZ503', 'LZ501']
Thời gian:   [12, 18, 27, 35, 42]
Dữ liệu gốc: ['LZ501', 'LZ502', 'LZ503', 'LZ504', 'LZ505'] [42, 18, 35, 12, 27]
Gần nhất: LZ504 (12 phút) | Xa nhất: LZ501 (42 phút)
Không có đơn
```

### 2. Vấn đề hiện tại

Shipper và trưởng điểm giao phản ánh:

- Màn hình "Thứ tự giao" hiện thời gian tăng dần rất đẹp, nhưng shipper đến lấy đơn `LZ501` (ghi 12 phút) thì đó lại là đơn xa nhất.
- Sau khi màn hình "Thứ tự giao" chạy, màn hình "Đơn theo giờ nhận" hiện sai thời gian của mọi đơn.
- Đầu ca sáng, khi chưa có đơn, màn hình điểm giao báo lỗi và tắt.

Nhắc lại kiến thức (Lesson 01):

- `b = a` không tạo list mới: hai tên cùng chỉ một list; xếp tại chỗ trên `b` là sửa luôn `a`. Muốn giữ list gốc, chép bằng `copy()` trước khi xếp.
- Khi dữ liệu nằm ở hai list song song, mọi lần đổi chỗ phải làm trên **cả hai** list, ở cùng hai vị trí.
- Luôn thử trường hợp rỗng: `x[0]` trên list rỗng gây `IndexError`.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `bang_don.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def delivery_board(codes, minutes):
    # Trả về (list mã, list phút) mới, xếp theo phút tăng dần bằng Selection sort.
    # codes[k] là mã đơn có thời gian giao dự kiến minutes[k].
    codes_out = codes.copy()
    minutes_out = minutes
    n = len(minutes_out)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if minutes_out[j] < minutes_out[min_index]:
                min_index = j
        minutes_out[i], minutes_out[min_index] = minutes_out[min_index], minutes_out[i]
    return codes_out, minutes_out


def summary(codes, minutes):
    # Dòng tóm tắt cho màn hình điểm giao: đơn gần nhất và đơn xa nhất.
    sorted_codes, sorted_minutes = delivery_board(codes, minutes)
    return "Gần nhất: %s (%d phút) | Xa nhất: %s (%d phút)" % (
        sorted_codes[0], sorted_minutes[0], sorted_codes[-1], sorted_minutes[-1])


if __name__ == "__main__":
    codes = ["LZ501", "LZ502", "LZ503", "LZ504", "LZ505"]
    minutes = [42, 18, 35, 12, 27]
    sorted_codes, sorted_minutes = delivery_board(codes, minutes)
    print("Thứ tự giao:", sorted_codes)
    print("Thời gian:  ", sorted_minutes)
    print("Dữ liệu gốc:", codes, minutes)
    print(summary(codes, minutes))
    print(summary([], []))
```

Kết quả hiển thị trên Console:

```plaintext
Thứ tự giao: ['LZ501', 'LZ502', 'LZ503', 'LZ504', 'LZ505']
Thời gian:   [12, 18, 27, 35, 42]
Dữ liệu gốc: ['LZ501', 'LZ502', 'LZ503', 'LZ504', 'LZ505'] [12, 18, 27, 35, 42]
Gần nhất: LZ501 (12 phút) | Xa nhất: LZ505 (42 phút)
Traceback (most recent call last):
  ...
    sorted_codes[0], sorted_minutes[0], sorted_codes[-1], sorted_minutes[-1])
IndexError: list index out of range
```

Đối chiếu với kết quả đúng: cột thời gian tăng dần nhưng mã vẫn theo thứ tự cũ (mã không đi cùng thời gian của nó); list `minutes` gốc đã bị xếp lại; dòng tóm tắt ghép sai mã với thời gian; khi không có đơn, chương trình dừng với `IndexError`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `delivery_board` của mã hiện tại trên kịch bản: ghi hai list sau mỗi lượt. Mã `LZ504` (12 phút) nằm ở đâu sau khi xếp?
- Dòng nào làm list `minutes` gốc bị xếp lại? Vì sao `codes` gốc thì không bị đổi?
- Dòng nào làm mã không đi cùng thời gian của nó? Cần sửa thêm gì ở bước đổi chỗ (B4)?
- Dòng nào làm chương trình dừng khi không có đơn? Lỗi xảy ra ở `delivery_board` hay `summary`?
- Có bao nhiêu lỗi tất cả? Với mỗi lỗi, ghi một bộ dữ liệu nhỏ nhất làm lộ lỗi đó.
- Sau khi sửa, `delivery_board` dùng thêm bao nhiêu bộ nhớ phụ theo n? Vì sao chấp nhận được ở bài này?
- Có 2.000 đơn: hàm tốn bao nhiêu phép so sánh và tối đa bao nhiêu lần đổi chỗ (mỗi lần đổi ở cả hai list tính một lần)?
- Ghi năm bộ dữ liệu thử: rỗng; một đơn; hai đơn cùng thời gian; đơn gần nhất ở cuối; đơn đã xếp sẵn. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `delivery_board` và `summary` trong `bang_don.py`. Không đổi tên hàm, tham số, định dạng dòng tóm tắt; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python bang_don.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex05`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-05 rồi chép các tệp vào kho: `bang_don.py`, `test_bang_don.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `bang_don.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
