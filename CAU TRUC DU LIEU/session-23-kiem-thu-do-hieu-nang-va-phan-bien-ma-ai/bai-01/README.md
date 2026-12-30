# Lỗi công cụ chạy bảng test của nhóm kiểm thử KiotViet

### 1. Bối cảnh nghiệp vụ

![Bảng test năm dòng chỉ chạy ba dòng rồi dừng; thêm một dòng danh sách rỗng thì cả công cụ dừng vì lỗi.](minh_hoa.png)

*Bảng test năm dòng chỉ chạy ba dòng rồi dừng; thêm một dòng danh sách rỗng thì cả công cụ dừng vì lỗi.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Màn hình bán hàng tìm một mã hàng trong danh sách mã đã xếp của kệ bằng tìm kiếm nhị phân. Trước khi phát hành, mỗi hàm phải qua một **bảng test**: mỗi dòng gồm bộ tham số và kết quả mong đợi. Nhóm có công cụ nội bộ `run_table(func, cases)` làm đúng việc của `pytest.mark.parametrize` (Lesson 01) để chạy bảng ngay trong ứng dụng quản trị. Đặc tả:

- Đầu vào: hàm cần kiểm thử và bảng `cases`, mỗi dòng là `(args, expected)` với `args` là tuple tham số.
- Đầu ra: list các dòng chữ, mỗi dòng của bảng một dòng kết quả, **đánh số từ 1**, dòng cuối là tổng kết `<số không đạt> failed, <số đạt> passed`.
- Giải thuật: B1 lấy dòng kế tiếp, hết dòng thì ghi tổng kết; B2 gọi hàm với các tham số của dòng; B3 kết quả bằng mong đợi thì ghi `dòng k: đạt`, khác thì ghi `dòng k: không đạt, trả ..., mong đợi ...`; hàm **báo lỗi** thì ghi `dòng k: lỗi <tên loại lỗi>` và tính là không đạt; B4 **quay lại B1**: một dòng không đạt không được che các dòng sau.

Kịch bản kiểm tra (đoạn cuối tệp) chạy bảng sáu dòng thuộc các nhóm biên (rỗng, một phần tử, đầu, cuối, giữa, không tồn tại) trên `find_product_v1`, bản còn lỗi đang chờ kiểm thử: trước là năm dòng cuối, sau là cả sáu dòng, cuối cùng là dòng tổng kết của bản đã sửa `find_product`.

Kết quả đúng cần hiển thị:

```plaintext
dòng 1: đạt
dòng 2: đạt
dòng 3: không đạt, trả None, mong đợi 3
dòng 4: đạt
dòng 5: đạt
1 failed, 4 passed
---
dòng 1: lỗi IndexError
dòng 2: đạt
dòng 3: đạt
dòng 4: không đạt, trả None, mong đợi 3
dòng 5: đạt
dòng 6: đạt
2 failed, 4 passed
---
0 failed, 6 passed
```

### 2. Vấn đề hiện tại

Nhóm kiểm thử phản ánh về `run_table`:

- Bảng năm dòng báo `1 failed, 2 passed`: hai dòng cuối không hề được chạy, nên không ai biết chúng đạt hay không.
- Số dòng trong báo cáo lệch với số dòng trong bảng: dòng đầu tiên của bảng được ghi là "dòng 0".
- Thêm dòng danh sách rỗng vào đầu bảng thì cả công cụ dừng với `IndexError`, không in được dòng kết quả nào.

Nhắc lại kiến thức (Lesson 01):

- Với `parametrize`, mỗi dòng của bảng là một test riêng: một dòng không đạt không làm dừng các dòng sau.
- Một dòng làm hàm báo lỗi ngoài ý muốn cũng là một dòng không đạt, và phải được báo kèm loại lỗi.
- Bảng test đi qua năm nhóm biên; nhóm "rỗng" thường làm lộ lỗi chỉ số.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `chay_bang_test.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def find_product(codes, code):
    # Có sẵn. Bản đã sửa: tìm nhị phân mã hàng trong list đã xếp, trả vị trí hoặc None.
    lo, hi = 0, len(codes) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if codes[mid] == code:
            return mid
        elif codes[mid] < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def find_product_v1(codes, code):
    # Có sẵn. Bản đang kiểm thử, còn lỗi: KHÔNG sửa hàm này, nó là dữ liệu để thử run_table.
    if codes[0] == code:
        return 0
    lo, hi = 0, len(codes) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if codes[mid] == code:
            return mid
        elif codes[mid] < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def run_table(func, cases):
    # Chạy từng dòng (args, expected) của bảng; trả list dòng kết quả, dòng cuối là tổng kết.
    lines = []
    failed = 0
    for number, (args, expected) in enumerate(cases):
        actual = func(*args)
        if actual == expected:
            lines.append(f"dòng {number}: đạt")
        else:
            failed += 1
            lines.append(f"dòng {number}: không đạt, trả {actual!r}, mong đợi {expected!r}")
            break
    lines.append(f"{failed} failed, {len(lines) - failed} passed")
    return lines


SHELF = ["A1", "B2", "C3", "D4"]
TABLE = [
    (([], "A1"), None),
    ((["A1"], "A1"), 0),
    ((SHELF, "A1"), 0),
    ((SHELF, "D4"), 3),
    ((SHELF, "B2"), 1),
    ((SHELF, "Z9"), None),
]

if __name__ == "__main__":
    for line in run_table(find_product_v1, TABLE[1:]):
        print(line)
    print("---")
    for line in run_table(find_product_v1, TABLE):
        print(line)
    print("---")
    print(run_table(find_product, TABLE)[-1])
```

Kết quả hiển thị trên Console:

```plaintext
dòng 0: đạt
dòng 1: đạt
dòng 2: không đạt, trả None, mong đợi 3
1 failed, 2 passed
---
Traceback (most recent call last):
  ...
    if codes[0] == code:
IndexError: list index out of range
```

Đối chiếu với kết quả đúng: bảng năm dòng dừng ở dòng không đạt đầu tiên và đánh số từ 0; bảng sáu dòng làm chương trình dừng vì lỗi của hàm đang kiểm thử lọt ra ngoài `run_table`. Hai hàm `find_product` và `find_product_v1` là dữ liệu thử, lỗi cần sửa nằm trong `run_table`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `run_table(find_product_v1, TABLE[1:])` trên mã hiện tại: ghi giá trị `number`, kết quả gọi hàm và dòng được ghi ở từng vòng lặp; vòng lặp kết thúc ở đâu, vì sao?
- Lệnh nào làm các dòng sau dòng không đạt không được chạy? Lỗi này trái với bước nào của giải thuật?
- Vì sao dòng đầu của bảng bị ghi là "dòng 0"? Sửa ở đâu?
- Vì sao dòng `([], "A1")` làm cả chương trình dừng? `find_product_v1` báo lỗi ở dòng lệnh nào? Sau khi sửa, `run_table` ghi gì cho dòng này?
- Sau khi bỏ lệnh dừng, biểu thức tính số dòng đạt trong dòng tổng kết còn đúng không? Giải thích bằng bảng sáu dòng.
- Trong hai dòng không đạt của bảng sáu dòng, dòng nào thuộc nhóm biên nào? Mỗi dòng chỉ ra lỗi gì của `find_product_v1`?
- Ghi năm bảng thử cho `run_table`: bảng rỗng; mọi dòng đạt; mọi dòng không đạt; có dòng báo lỗi ở giữa; kết quả là chuỗi. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `run_table` trong `chay_bang_test.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi thông báo.
- Không sửa `find_product`, `find_product_v1`, bảng `TABLE` và đoạn chạy thử.
- Chạy `python chay_bang_test.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 7 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex01`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-01 rồi chép các tệp vào kho: `chay_bang_test.py`, `test_chay_bang_test.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `chay_bang_test.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
