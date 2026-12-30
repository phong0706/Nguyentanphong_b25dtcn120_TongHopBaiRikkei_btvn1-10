# Lỗi hàm đo hiệu năng làm sai bảng số đo của KiotViet

### 1. Bối cảnh nghiệp vụ

![Bảng số đo ghi 0.056 ms cho một hàm thật ra tốn 2 ms, và tỉ lệ khi n gấp đôi không ổn định.](minh_hoa.png)

*Bảng số đo ghi 0.056 ms cho một hàm thật ra tốn 2 ms, và tỉ lệ khi n gấp đôi không ổn định.*

Bạn là kỹ sư phần mềm trong nhóm hiệu năng của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Nhóm dùng hàm `measure` (Lesson 04) để đo các hàm xử lý danh mục hàng trước mỗi bản phát hành. Đặc tả:

- `measure(func, make_input, sizes, repeat=5, clock=None)`: với mỗi kích thước `n`: B1 gọi `make_input(n)` **một lần**, **ngoài phần bấm giờ**; B2 chạy `func(data)` đúng `repeat` lần, mỗi lần đọc đồng hồ ngay trước và ngay sau lời gọi; B3 giữ lần **nhỏ nhất** (các lần chậm hơn là do máy bận việc khác); B4 ghi `(n, mili giây)`. Đồng hồ `clock()` trả thời điểm tính bằng **giây**; không truyền thì dùng `time.perf_counter`.
- `table(rows)`: các dòng `n | mili giây | tỉ lệ so với dòng trên` (đã viết đúng, không cần sửa).

Để kết quả không phụ thuộc máy chấm, kịch bản kiểm tra dùng **đồng hồ giả lập** `SimClock` có sẵn: `load_catalog(n)` "tốn" 0.05 giây cho mỗi 1.000 mã khi tạo danh mục, `scan_catalog` "tốn" 0.002 giây cho mỗi 1.000 mã khi quét, cộng thêm một khoản máy làm chậm khác nhau ở mỗi lần chạy (`NOISE`, có lần bằng 0). Hàm quét là O(n), nên bảng đúng phải có thời gian 2, 4, 8, 16 mili giây và tỉ lệ 2.0.

Kết quả đúng cần hiển thị:

```plaintext
 1000 | 2.000 ms
 2000 | 4.000 ms | x2.0
 4000 | 8.000 ms | x2.0
 8000 | 16.000 ms | x2.0
```

### 2. Vấn đề hiện tại

Trưởng nhóm phản ánh về bảng số đo tuần này:

- Hàm quét danh mục, vốn chỉ vài mili giây, được ghi "0.056 ms" ở n = 1.000; con số nhỏ hơn thực tế hàng chục lần.
- Đo lại nhiều lần thì số nhảy lung tung; tỉ lệ khi n gấp đôi là 1.9, 2.0, 2.0 chứ không ổn định ở 2.0 như hàm O(n) trên đồng hồ giả lập phải có.
- Một kỹ sư đo hàm sắp xếp bằng `measure` và thấy thời gian "sắp xếp" gần bằng thời gian sinh dữ liệu.

Nhắc lại kiến thức (Lesson 04):

- Dữ liệu được tạo **trước** khi bấm giờ; chỉ lời gọi hàm nằm giữa hai lần đọc đồng hồ.
- Chạy vài lần và giữ lần **nhỏ nhất**.
- Đồng hồ trả giây; bảng báo cáo ghi mili giây (nhân 1000).

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `do_hieu_nang.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
class SimClock:
    # Có sẵn. Đồng hồ giả lập: now() trả thời điểm hiện tại (giây), spend(s) cho thời gian trôi thêm s giây.
    def __init__(self):
        self.t = 0.0

    def now(self):
        return self.t

    def spend(self, seconds):
        self.t += seconds


CLOCK = SimClock()
NOISE = [0.004, 0.0, 0.001, 0.0005, 0.002]  # lần chạy thứ k bị máy làm chậm thêm NOISE[k % 5] giây
RUNS = [0]


def load_catalog(n):
    # Có sẵn. Tạo danh mục n mã hàng; việc tạo tốn 0.05 giây cho mỗi 1.000 mã.
    CLOCK.spend(0.05 * n / 1000)
    return list(range(n))


def scan_catalog(catalog):
    # Có sẵn. Quét cả danh mục: tốn 0.002 giây cho mỗi 1.000 mã, cộng thêm phần máy làm chậm.
    CLOCK.spend(0.002 * len(catalog) / 1000 + NOISE[RUNS[0] % 5])
    RUNS[0] += 1


def measure(func, make_input, sizes, repeat=5, clock=None):
    # Bảng (n, mili giây): mỗi n tạo dữ liệu một lần ngoài phần bấm giờ, chạy func repeat lần, giữ lần nhỏ nhất.
    if clock is None:
        import time
        clock = time.perf_counter
    rows = []
    for n in sizes:
        best = 0
        for _ in range(repeat):
            start = clock()
            data = make_input(n)
            func(data)
            elapsed = clock() - start
            if elapsed > best:
                best = elapsed
        rows.append((n, best))
    return rows


def table(rows):
    # Các dòng của bảng số đo: n, mili giây (3 chữ số thập phân), tỉ lệ so với dòng trên (1 chữ số).
    lines = []
    for k, (n, ms) in enumerate(rows):
        ratio = "" if k == 0 else f" | x{ms / rows[k - 1][1]:.1f}"
        lines.append(f"{n:>5} | {ms:.3f} ms{ratio}")
    return lines


if __name__ == "__main__":
    rows = measure(scan_catalog, load_catalog, [1000, 2000, 4000, 8000], clock=CLOCK.now)
    for line in table(rows):
        print(line)
```

Kết quả hiển thị trên Console:

```plaintext
 1000 | 0.056 ms
 2000 | 0.108 ms | x1.9
 4000 | 0.212 ms | x2.0
 8000 | 0.420 ms | x2.0
```

Đối chiếu với kết quả đúng: thời gian phải là 2, 4, 8, 16 mili giây và tỉ lệ đúng 2.0. Đồng hồ giả lập, `load_catalog`, `scan_catalog` và `table` không đổi, nên lỗi nằm trong `measure`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Với n = 1.000, tính tay thời gian "thật" của một lần `scan_catalog` không bị máy làm chậm, và thời gian `load_catalog`. Mã hiện tại bấm giờ những việc gì giữa hai lần đọc đồng hồ?
- Dòng nào đặt việc tạo dữ liệu vào trong phần bấm giờ? Lỗi này trái với bước nào? Ngoài việc làm sai số đo, nó còn làm `make_input` bị gọi thừa bao nhiêu lần cho mỗi kích thước?
- Mã hiện tại giữ lần chạy nào trong `repeat` lần? Vì sao lần đó không đại diện cho chi phí của hàm? Sửa điều kiện và giá trị khởi đầu của `best` thế nào?
- Vì sao số ở n = 1.000 lại là "0.056"? Thiếu phép đổi đơn vị nào?
- Sau khi sửa, tính tay cả bốn dòng của bảng với dãy `NOISE` đã cho: lần chạy nào của mỗi kích thước được giữ?
- Vì sao hàm nhận tham số `clock` thay vì gọi thẳng `time.perf_counter`? Nêu lợi ích cho việc viết test.
- Ghi năm bộ thử cho `measure`: `repeat = 1`; `sizes` rỗng; lần chậm nhất nằm đầu; lần chậm nhất nằm cuối; `make_input` rất chậm. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `measure` trong `do_hieu_nang.py` đúng đặc tả. Không đổi tên hàm, tham số.
- Không sửa `SimClock`, `load_catalog`, `scan_catalog`, `table` và đoạn chạy thử.
- Chạy `python do_hieu_nang.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 7 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex07`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-07 rồi chép các tệp vào kho: `do_hieu_nang.py`, `test_do_hieu_nang.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `do_hieu_nang.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
