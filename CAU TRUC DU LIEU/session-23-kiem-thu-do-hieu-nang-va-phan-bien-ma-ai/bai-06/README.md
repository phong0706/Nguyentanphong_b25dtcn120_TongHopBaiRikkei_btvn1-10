# Lỗi công cụ thu nhỏ bộ dữ liệu sai của KiotViet

### 1. Bối cảnh nghiệp vụ

![Công cụ thu nhỏ trả về ba hóa đơn, trong khi chỉ cần hai hóa đơn cùng giá trị là đủ làm lộ lỗi.](minh_hoa.png)

*Công cụ thu nhỏ trả về ba hóa đơn, trong khi chỉ cần hai hóa đơn cùng giá trị là đủ làm lộ lỗi.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Báo cáo cuối ca cộng giá trị (nghìn đồng) các hóa đơn của ca. Bản mới `revenue_fast` bị phép đối chiếu với `revenue_brute` bắt lỗi trên một ca có sáu hóa đơn. Sáu hóa đơn còn khó chạy tay, nên nhóm dùng công cụ **thu nhỏ bộ dữ liệu** (Lesson 02) trước khi tìm nguyên nhân. Đặc tả:

- `shrink(data, fails)`: `data` là list, `fails(list)` trả `True` nếu list đó làm lộ lỗi. Giải thuật: B1 lần lượt **từ trái sang**, thử bỏ một phần tử; B2 nếu bản ngắn hơn **vẫn làm lộ lỗi** thì giữ bản ngắn hơn và **quay lại B1 từ vị trí đầu**; B3 đi hết một lượt mà bỏ phần tử nào cũng hết lỗi thì dừng, trả bản hiện có. Kết quả là bộ **nhỏ nhất**: bỏ thêm bất kỳ phần tử nào cũng hết lỗi. Không sửa list của người gọi.
- `shrink_report(data, fails)`: trả `<bộ gốc> → <bộ nhỏ nhất> (bỏ k phần tử)`. Nếu chính bộ gốc không làm lộ lỗi thì trả `<bộ gốc>: bộ này không làm lộ lỗi`.

Kịch bản kiểm tra (đoạn cuối tệp): thu nhỏ ca sáu hóa đơn `[120, 85, 120, 60, 85, 300]`; ca `[55, 55, 70, 70]`; ca `[0, 40, 0]` (hai hóa đơn 0 đồng của hàng tặng, không làm lộ lỗi); cuối cùng in lại ca ban đầu.

Kết quả đúng cần hiển thị:

```plaintext
[85, 85]
[120, 85, 120, 60, 85, 300] → [85, 85] (bỏ 4 phần tử)
[55, 55, 70, 70] → [70, 70] (bỏ 2 phần tử)
[0, 40, 0]: bộ này không làm lộ lỗi
[120, 85, 120, 60, 85, 300]
```

### 2. Vấn đề hiện tại

Nhóm kiểm thử phản ánh về `shrink`:

- Ca sáu hóa đơn thu nhỏ còn `[85, 60, 85]`. Một kỹ sư chạy tay thì thấy bỏ hóa đơn 60 đi lỗi vẫn còn: kết quả chưa phải bộ nhỏ nhất.
- Ca `[55, 55, 70, 70]` thu nhỏ còn ba hóa đơn, trong khi hai hóa đơn là đủ làm lộ lỗi.
- Ca `[0, 40, 0]` không làm lộ lỗi nhưng báo cáo vẫn ghi "bỏ 0 phần tử", làm người đọc tưởng đó là bộ sai nhỏ nhất.

Nhắc lại kiến thức (Lesson 02):

- Thu nhỏ: thử bỏ từng phần tử; hai hàm vẫn khác nhau thì giữ bản ngắn hơn **và làm lại**, đến khi bỏ phần tử nào cũng hết sai.
- Sau khi bỏ một phần tử, vị trí của các phần tử phía sau đều lùi một bước; đi tiếp với chỉ số cũ sẽ bỏ sót phần tử.
- Bộ đã thu nhỏ được thêm vào bảng test biên.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `thu_nho.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def revenue_brute(amounts):
    # Có sẵn. Bản đối chứng: tổng doanh thu của ca là tổng mọi hóa đơn.
    total = 0
    for amount in amounts:
        total += amount
    return total


def revenue_fast(amounts):
    # Có sẵn. Bản đang kiểm thử, còn lỗi: KHÔNG sửa hàm này.
    return sum(set(amounts))


def fails(amounts):
    # Có sẵn. True nếu bộ hóa đơn này làm hai hàm cho kết quả khác nhau.
    return revenue_fast(amounts) != revenue_brute(amounts)


def shrink(data, fails):
    # Thu nhỏ list data: bỏ thử từng phần tử từ trái sang; bản ngắn hơn vẫn lộ lỗi thì giữ và làm lại từ đầu.
    for k in range(len(data)):
        smaller = data[:k] + data[k + 1:]
        if fails(smaller):
            data = smaller
    return data


def shrink_report(data, fails):
    # Dòng báo cáo thu nhỏ; bộ không làm lộ lỗi thì báo rõ.
    small = shrink(data, fails)
    return f"{data} → {small} (bỏ {len(data) - len(small)} phần tử)"


if __name__ == "__main__":
    shift = [120, 85, 120, 60, 85, 300]
    print(shrink(shift, fails))
    print(shrink_report(shift, fails))
    print(shrink_report([55, 55, 70, 70], fails))
    print(shrink_report([0, 40, 0], fails))
    print(shift)
```

Kết quả hiển thị trên Console:

```plaintext
[85, 60, 85]
[120, 85, 120, 60, 85, 300] → [85, 60, 85] (bỏ 3 phần tử)
[55, 55, 70, 70] → [55, 70, 70] (bỏ 1 phần tử)
[0, 40, 0] → [0, 40, 0] (bỏ 0 phần tử)
[120, 85, 120, 60, 85, 300]
```

Đối chiếu với kết quả đúng: hai ca đầu phải thu nhỏ còn đúng hai hóa đơn cùng giá trị; ca `[0, 40, 0]` phải được báo là không làm lộ lỗi. Ba hàm có sẵn không đổi, nên lỗi nằm trong `shrink` và `shrink_report`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `shrink` hiện tại trên `[120, 85, 120, 60, 85, 300]`: với từng `k`, ghi `data` trước khi bỏ, bản `smaller`, giá trị `fails(smaller)` và `data` sau đó.
- Sau khi `data` được thay bằng bản ngắn hơn ở `k = 0`, phần tử ở vị trí nào không bao giờ được thử bỏ? Lỗi này trái với bước nào của giải thuật?
- Vì sao với `k = 4` và `k = 5` mã hiện tại không báo lỗi chỉ số dù `data` chỉ còn ba phần tử? Khi đó `smaller` là gì?
- Chạy tay giải thuật đúng trên cùng dữ liệu: ghi từng lần bỏ thành công cho tới bộ nhỏ nhất. Cần bao nhiêu lượt quay lại đầu?
- Bộ nhỏ nhất cho biết gì về lỗi của `revenue_fast`? Vì sao ca `[0, 40, 0]` có hai hóa đơn trùng giá trị mà không làm lộ lỗi?
- Vì sao `shrink` không được sửa list của người gọi? Chỉ ra phép toán trong lời giải bảo đảm điều đó.
- Với list n phần tử, `fails` được gọi nhiều nhất khoảng bao nhiêu lần? Viết theo n.
- Ghi năm bộ thử cho `shrink`: bộ đã nhỏ nhất; bộ không lộ lỗi; list rỗng; điều kiện "tổng từ 10 trở lên" với `[9, 1, 1, 9]`; điều kiện "có số 7". Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `shrink` và `shrink_report` trong `thu_nho.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi thông báo.
- Không sửa ba hàm có sẵn và đoạn chạy thử.
- Chạy `python thu_nho.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 6 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex06`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-06 rồi chép các tệp vào kho: `thu_nho.py`, `test_thu_nho.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `thu_nho.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
