# Lỗi sinh dữ liệu thử làm phép đối chiếu của KiotViet mất tác dụng

### 1. Bối cảnh nghiệp vụ

![Phần lớn dữ liệu thử sinh ra không hợp lệ, và lỗi thật của bộ lọc giá không bao giờ được chạm tới.](minh_hoa.png)

*Phần lớn dữ liệu thử sinh ra không hợp lệ, và lỗi thật của bộ lọc giá không bao giờ được chạm tới.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Bộ lọc "Giá từ ... đến ..." đếm số mặt hàng có giá trong khoảng `[low, high]` trên danh sách giá đã xếp. Bản mới `count_fast` dùng `bisect` và đang được **đối chiếu** với bản đối chứng `count_brute` (Lesson 02). Phần sinh dữ liệu có đặc tả:

- `random_case(rng)`: sinh một bộ `(prices, low, high)`, **chỉ dùng** bộ sinh số `rng` được truyền vào, theo đúng thứ tự: số phần tử `size` từ 0 đến 8; rồi `size` giá, mỗi giá từ 0 đến 9, **xếp tăng dần**; rồi `low` từ 0 đến 9; cuối cùng `high` từ `low` đến 9. Danh sách ngắn và khoảng giá trị hẹp để hay có giá trùng và giá rơi đúng biên.
- `make_cases(seed, count)`: tạo `random.Random(seed)` rồi gọi `random_case` đúng `count` lần. Cùng `seed` thì cùng các bộ dữ liệu.

Các hàm `count_brute`, `count_fast`, `count_failures`, `describe` có sẵn. Kịch bản kiểm tra (đoạn cuối tệp): in ba bộ đầu của hạt giống 1, thống kê 200 bộ, số bộ làm lộ lỗi của `count_fast`, và kiểm tra chạy lại có ra đúng các bộ đó không.

Kết quả đúng cần hiển thị:

```plaintext
[([1, 9], 4, 4), ([0, 1, 3, 6, 7, 7, 7], 6, 9), ([], 7, 8)]
200 bộ: 26 rỗng, 108 có giá trùng, 63 có giá bằng high, 0 không hợp lệ
số bộ làm lộ lỗi: 63
chạy lại có ra đúng các bộ đó: True
```

### 2. Vấn đề hiện tại

Nhóm kiểm thử phản ánh:

- Thống kê cho thấy phần lớn các bộ sinh ra không hợp lệ: khoảng có `low` lớn hơn `high`, danh sách giá chưa xếp. Những bộ đó không kiểm tra được gì.
- Cả 200 bộ không bộ nào làm lộ lỗi, dù cửa hàng đã báo bộ lọc đếm thiếu mặt hàng có giá đúng bằng giá trần.
- Một kỹ sư thấy bộ sai, sửa mã rồi chạy lại để kiểm tra: lần sau sinh ra các bộ hoàn toàn khác, không tìm lại được bộ cũ, dù đã truyền hạt giống.

Nhắc lại kiến thức (Lesson 02):

- Dữ liệu thử phải **hợp lệ** theo điều kiện đầu vào của hàm (ở đây: danh sách đã xếp, `low <= high`).
- Khoảng giá trị **hẹp** làm giá trùng và giá trùng biên xuất hiện thường xuyên; khoảng một triệu giá trị thì gần như không bao giờ.
- Hạt giống cố định thì lần chạy sau sinh lại đúng các bộ đó; mọi số ngẫu nhiên phải lấy từ cùng một `rng`.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `sinh_du_lieu.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử). Vì mã hiện tại không dùng hạt giống, mỗi lần chạy in một kết quả khác; dưới đây là một lần chạy:

```python
import random
from bisect import bisect_left


def count_brute(prices, low, high):
    # Có sẵn. Bản đối chứng: đếm số giá nằm trong khoảng [low, high].
    count = 0
    for price in prices:
        if low <= price <= high:
            count += 1
    return count


def count_fast(prices, low, high):
    # Có sẵn. Bản đang kiểm thử, còn lỗi ở đầu trên của khoảng: KHÔNG sửa hàm này.
    return bisect_left(prices, high) - bisect_left(prices, low)


def count_failures(cases):
    # Có sẵn. Số bộ làm count_fast khác count_brute.
    return sum(1 for prices, low, high in cases if count_fast(prices, low, high) != count_brute(prices, low, high))


def describe(cases):
    # Có sẵn. Thống kê bảng dữ liệu thử.
    empty = sum(1 for prices, low, high in cases if not prices)
    repeated = sum(1 for prices, low, high in cases if len(set(prices)) < len(prices))
    on_edge = sum(1 for prices, low, high in cases if high in prices)
    invalid = sum(1 for prices, low, high in cases if low > high or prices != sorted(prices))
    return f"{len(cases)} bộ: {empty} rỗng, {repeated} có giá trùng, {on_edge} có giá bằng high, {invalid} không hợp lệ"


def random_case(rng):
    # Một bộ (prices, low, high) sinh từ rng: 0 đến 8 giá đã xếp tăng dần, mọi số từ 0 đến 9, low <= high.
    size = random.randint(0, 8)
    prices = [rng.randint(0, 1000000) for _ in range(size)]
    low = rng.randint(0, 9)
    high = rng.randint(0, 9)
    return prices, low, high


def make_cases(seed, count):
    # count bộ dữ liệu sinh từ hạt giống seed; cùng seed thì cùng các bộ.
    rng = random.Random()
    return [random_case(rng) for _ in range(count)]


if __name__ == "__main__":
    print(make_cases(1, 3))
    cases = make_cases(1, 200)
    print(describe(cases))
    print("số bộ làm lộ lỗi:", count_failures(cases))
    print("chạy lại có ra đúng các bộ đó:", cases == make_cases(1, 200))
```

Kết quả hiển thị trên Console:

```plaintext
[([925414, 867044], 3, 4), ([662323, 779906, 445819, 58450, 808513], 1, 4), ([590419, 738407, 8299, 51009, 642096, 821104, 406053], 2, 9)]
200 bộ: 21 rỗng, 0 có giá trùng, 0 có giá bằng high, 165 không hợp lệ
số bộ làm lộ lỗi: 0
chạy lại có ra đúng các bộ đó: False
```

Đối chiếu với kết quả đúng: ba bộ đầu phải gồm các giá từ 0 đến 9 đã xếp; thống kê phải có nhiều bộ có giá trùng và giá bằng `high`, không có bộ không hợp lệ; chạy lại phải ra đúng các bộ đó. Bốn hàm có sẵn không đổi, nên lỗi nằm trong `random_case` và `make_cases`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chỉ ra dòng làm `low` có thể lớn hơn `high`. Với bộ `([3, 5], 7, 2)`, `count_brute` và `count_fast` trả gì? Vì sao bộ không hợp lệ không cho biết gì về hàm đang kiểm thử?
- Dòng nào làm danh sách giá chưa xếp và có giá trị rất lớn? Vì sao `count_fast` cần danh sách đã xếp?
- Lỗi thật của `count_fast` chỉ lộ ra khi dữ liệu có đặc điểm gì? Ước lượng khả năng một bộ có đặc điểm đó khi giá lấy từ 0 đến 1.000.000 và khi lấy từ 0 đến 9.
- Tìm hai chỗ làm dữ liệu không lặp lại giữa hai lần chạy dù đã truyền `seed`. Vì sao chỉ sửa một chỗ là chưa đủ?
- Sau khi sửa, chạy tay ba bộ đầu của hạt giống 1 qua `count_brute` và `count_fast`: bộ nào làm hai hàm khác nhau, mỗi hàm trả gì?
- Thứ tự các lời gọi `rng.randint` trong `random_case` có ảnh hưởng đến dữ liệu sinh ra không? Điều gì xảy ra nếu sinh `low` trước `size`?
- Ghi bốn kiểm tra cho phần sinh dữ liệu: mọi bộ hợp lệ; cùng hạt giống cùng dữ liệu; khác hạt giống khác dữ liệu; `count = 0`. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `random_case` và `make_cases` trong `sinh_du_lieu.py` đúng đặc tả, kể cả thứ tự sinh số. Không đổi tên hàm, tham số.
- Không sửa bốn hàm có sẵn và đoạn chạy thử.
- Chạy `python sinh_du_lieu.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 6 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex05`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-05 rồi chép các tệp vào kho: `sinh_du_lieu.py`, `test_sinh_du_lieu.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `sinh_du_lieu.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
