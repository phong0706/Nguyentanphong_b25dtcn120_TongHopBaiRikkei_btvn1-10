# Lỗi công cụ phát hiện hàm sửa dữ liệu đầu vào của KiotViet

### 1. Bối cảnh nghiệp vụ

![Công cụ báo "giữ nguyên dữ liệu" cho cả hàm vừa xếp lại danh sách giá của người gọi.](minh_hoa.png)

*Công cụ báo "giữ nguyên dữ liệu" cho cả hàm vừa xếp lại danh sách giá của người gọi.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Nhóm bắt đầu dùng trợ lý AI để viết các hàm nhỏ. Theo quy trình phản biện năm bước (Lesson 03), ở bước test biên phải trả lời câu hỏi: hàm có **sửa dữ liệu được truyền vào** không. Một hàm trả kết quả đúng nhưng lặng lẽ xếp lại danh sách đơn của người gọi là có **tác dụng phụ**. Nhóm viết công cụ `check_input(func, args)`, đặc tả:

- Chụp lại các tham số **trước** lời gọi: tham số là `list` hoặc `dict` thì chụp bằng **bản sao** (`list(...)`, `dict(...)`), kiểu khác giữ nguyên.
- Gọi `func(*args)`. Nếu hàm **báo lỗi**, vẫn kiểm tra dữ liệu, và thêm ` (hàm báo <tên loại lỗi>)` vào cuối chuỗi trả về.
- So từng tham số sau lời gọi với bản chụp, theo thứ tự. Trả `sửa tham số thứ k: <trước> → <sau>` cho tham số **đầu tiên** bị sửa, `k` **đếm từ 1**. Xét **hết mọi tham số** rồi mới được trả `giữ nguyên dữ liệu`.

Kịch bản kiểm tra (đoạn cuối tệp) chạy công cụ trên năm hàm có sẵn: `total` (không sửa gì), bốn hàm do AI viết `ai_cheapest`, `ai_merge`, `ai_restock`, `ai_first`.

Kết quả đúng cần hiển thị:

```plaintext
total      : giữ nguyên dữ liệu
ai_cheapest: sửa tham số thứ 1: [30, 10, 20] → [10, 20, 30]
ai_merge   : sửa tham số thứ 1: [101, 102] → [101, 102, 201]
ai_merge   : giữ nguyên dữ liệu
ai_restock : sửa tham số thứ 1: {'SP01': 5} → {'SP01': 5, 'SP02': 3}
ai_first   : giữ nguyên dữ liệu (hàm báo IndexError)
```

### 2. Vấn đề hiện tại

Nhóm kiểm thử phản ánh về `check_input`:

- Mọi hàm đều được báo "giữ nguyên dữ liệu", kể cả `ai_cheapest`, hàm vừa làm màn hình đơn hàng hiện sai thứ tự vì xếp lại danh sách giá của người gọi.
- Với hàm có hai tham số, công cụ chỉ nhìn tham số thứ nhất.
- `ai_first` báo lỗi với danh sách rỗng làm cả công cụ dừng, không có dòng kết quả.

Nhắc lại kiến thức (Lesson 03):

- Tác dụng phụ không hiện ra ở giá trị trả về; muốn thấy phải so dữ liệu **trước và sau** lời gọi.
- `before = list(args)` chỉ tạo list mới chứa **chính các danh sách cũ**; khi hàm sửa danh sách, "bản chụp" đổi theo. Phải sao chép từng tham số.
- Lời gọi làm hàm báo lỗi vẫn có thể đã sửa dữ liệu trước khi lỗi xảy ra.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `kiem_tra_tac_dung_phu.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def total(prices):
    # Có sẵn. Tổng giá trị đơn hàng.
    return sum(prices)


def ai_cheapest(prices, k):
    # Có sẵn. Mã do trợ lý AI viết: k giá thấp nhất. KHÔNG sửa hàm này.
    prices.sort()
    return prices[:k]


def ai_merge(day_orders, night_orders):
    # Có sẵn. Mã do trợ lý AI viết: gộp đơn ca ngày và ca đêm. KHÔNG sửa hàm này.
    for order in night_orders:
        day_orders.append(order)
    return day_orders


def ai_restock(stock, code, quantity):
    # Có sẵn. Mã do trợ lý AI viết: tồn kho mới sau khi nhập thêm. KHÔNG sửa hàm này.
    stock[code] = stock.get(code, 0) + quantity
    return stock


def ai_first(prices):
    # Có sẵn. Mã do trợ lý AI viết: giá đầu tiên của danh sách. KHÔNG sửa hàm này.
    return prices[0]


def check_input(func, args):
    # Gọi func(*args) rồi báo tham số đầu tiên bị sửa (đếm từ 1), hoặc "giữ nguyên dữ liệu".
    before = list(args)
    func(*args)
    for position, (old, new) in enumerate(zip(before, args)):
        if old != new:
            return f"sửa tham số thứ {position}: {old} → {new}"
        return "giữ nguyên dữ liệu"


if __name__ == "__main__":
    print("total      :", check_input(total, ([30, 10, 20],)))
    print("ai_cheapest:", check_input(ai_cheapest, ([30, 10, 20], 2)))
    print("ai_merge   :", check_input(ai_merge, ([101, 102], [201])))
    print("ai_merge   :", check_input(ai_merge, ([101, 102], [])))
    print("ai_restock :", check_input(ai_restock, ({"SP01": 5}, "SP02", 3)))
    print("ai_first   :", check_input(ai_first, ([],)))
```

Kết quả hiển thị trên Console:

```plaintext
total      : giữ nguyên dữ liệu
ai_cheapest: giữ nguyên dữ liệu
ai_merge   : giữ nguyên dữ liệu
ai_merge   : giữ nguyên dữ liệu
ai_restock : giữ nguyên dữ liệu
Traceback (most recent call last):
  ...
    return prices[0]
IndexError: list index out of range
```

Đối chiếu với kết quả đúng: `ai_cheapest`, `ai_merge` (khi ca đêm có đơn) và `ai_restock` phải được báo là sửa tham số thứ 1; `ai_first` phải có dòng kết quả kèm loại lỗi. Năm hàm có sẵn là dữ liệu thử, lỗi cần sửa nằm trong `check_input`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại với `ai_cheapest` và `([30, 10, 20], 2)`: sau dòng `before = list(args)`, `before[0]` và `args[0]` có phải cùng một danh sách không? Giá trị của cả hai sau lời gọi là gì?
- Vì sao phép so `old != new` luôn cho `False` với mã hiện tại? Cần chụp từng tham số thế nào?
- Lệnh `return "giữ nguyên dữ liệu"` đang thụt lề ở mức nào? Hậu quả với hàm có hai tham số? Đặt lại ở đâu?
- Số thứ tự tham số đang đếm từ mấy? Sửa ở đâu?
- Vì sao `ai_first([])` làm công cụ dừng? Sau khi sửa, công cụ trả gì? Nêu một hàm vừa sửa dữ liệu vừa báo lỗi và kết quả mong đợi của công cụ.
- Trong bốn hàm do AI viết, hàm nào có tác dụng phụ? Với mỗi hàm, viết lại một dòng để hàm trả kết quả đúng mà không sửa dữ liệu của người gọi (ghi vào `PHAN_TICH.md`, không sửa trong tệp).
- Vì sao `ai_merge([101, 102], [])` được báo "giữ nguyên dữ liệu" dù hàm có tác dụng phụ? Điều này nói gì về việc chọn dữ liệu thử?
- Ghi năm bộ thử cho `check_input`: hàm sửa tham số thứ hai; hàm sửa cả hai tham số; tham số không phải list; hàm không có tham số; hàm sửa rồi trả lại như cũ. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `check_input` trong `kiem_tra_tac_dung_phu.py` đúng đặc tả; được thêm hàm phụ. Không đổi tên hàm, tham số, chuỗi thông báo.
- Không sửa năm hàm có sẵn và đoạn chạy thử; không dùng module `copy`.
- Chạy `python kiem_tra_tac_dung_phu.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 7 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex08`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-08 rồi chép các tệp vào kho: `kiem_tra_tac_dung_phu.py`, `test_kiem_tra_tac_dung_phu.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `kiem_tra_tac_dung_phu.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
