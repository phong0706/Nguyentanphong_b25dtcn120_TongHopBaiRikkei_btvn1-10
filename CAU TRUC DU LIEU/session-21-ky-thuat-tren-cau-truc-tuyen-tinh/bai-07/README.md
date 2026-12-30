# Lỗi bộ đối chiếu loại nhầm hàm đúng của tính năng ghép dịch vụ trên iVIVU

### 1. Bối cảnh nghiệp vụ

![Bộ đối chiếu báo hàm đúng sai ở bốn trong sáu bộ dữ liệu, nên không phân biệt được hàm đúng với hàm sai.](minh_hoa.png)

*Bộ đối chiếu báo hàm đúng sai ở bốn trong sáu bộ dữ liệu, nên không phân biệt được hàm đúng với hàm sai.*

Bạn là kỹ sư phần mềm trong nhóm thanh toán của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Tính năng "dùng hết voucher cho hai dịch vụ" (tìm hai giá có tổng bằng đúng giá trị voucher) đang được viết lại cho nhanh hơn. Theo **bước 4 của quy trình tối ưu** (Lesson 01), mọi hàm mới phải qua **bộ đối chiếu**: chạy hàm mới và hàm vét cạn trên nhiều bộ dữ liệu nhỏ, rồi kiểm tra kết quả của hàm mới có **hợp lệ** không. Tệp `doi_chieu_ghep.py` có:

- Hai hàm cần kiểm tra (có sẵn, không sửa): `find_hash` duyệt một lượt với từ điển, nhóm tin là đúng; `adjacent_only` chỉ xét hai giá kề nhau, nhóm biết là sai, dùng để thử xem bộ đối chiếu có bắt được không.
- `brute(prices, budget)`: bản đối chiếu vét cạn, trả cặp `(i, j)` đầu tiên với `i < j`, hoặc `None`.
- `is_valid(prices, budget, result)`: `True` khi `result` là một đáp án đúng. Không có cặp nào thì đáp án đúng duy nhất là `None`. Có cặp thì `result` phải là **một cặp hợp lệ bất kỳ**: `0 <= i < j < len(prices)` và `prices[i] + prices[j] == budget`.
- `cross_check(func, cases)`: trả list số thứ tự (từ 1) của các bộ mà `func` trả kết quả không hợp lệ.

Kịch bản kiểm tra (đoạn cuối tệp) có sáu bộ: list rỗng; một giá 480 với voucher 960; hai giá 480; sáu dịch vụ với voucher 730; bộ `[400, 100, 500, 200]` với 600 (có **hai cặp đúng**: vị trí 0 và 3, vị trí 1 và 2); bộ `[100, 500, 300, 400]` với 500 (cặp đúng **không kề nhau**).

Kết quả đúng cần hiển thị:

```plaintext
find_hash: đạt mọi bộ
adjacent_only: sai ở bộ 6
```

### 2. Vấn đề hiện tại

Trưởng nhóm phản ánh sau lần chạy đầu:

- Bộ đối chiếu báo `find_hash` sai ở bốn trong sáu bộ, dù chạy tay từng bộ thì kết quả của nó đều là cặp có tổng đúng. Nhóm suýt bỏ một hàm đúng.
- Ở bộ 2 (chỉ có một giá 480, voucher 960), `find_hash` trả `None` là đúng mà vẫn bị báo sai.
- `adjacent_only` bị báo sai ở năm bộ, kể cả những bộ nó trả một cặp có tổng đúng, nên kết quả không giúp phân biệt hàm đúng với hàm sai.

Nhắc lại kiến thức (Lesson 01):

- Bản đối chiếu sai thì mọi lần đối chiếu sai theo: hàm vét cạn cũng phải qua bộ dữ liệu nhỏ (rỗng, một phần tử, hai phần tử trùng).
- Một bài toán có thể có nhiều đáp án đúng. Hai hàm đúng có thể trả hai cặp khác nhau, nên **không so hai kết quả bằng `==`**; kiểm tra tính hợp lệ của kết quả.
- Bộ dữ liệu nhỏ phải có trường hợp cặp đúng đứng xa nhau và trường hợp có hai cặp đúng.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `doi_chieu_ghep.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def find_hash(prices, budget):
    # Hàm cần kiểm tra thứ nhất: duyệt một lượt với từ điển.
    seen = {}
    for j in range(len(prices)):
        need = budget - prices[j]
        if need in seen:
            return seen[need], j
        seen[prices[j]] = j
    return None


def adjacent_only(prices, budget):
    # Hàm cần kiểm tra thứ hai: chỉ xét hai giá đứng kề nhau.
    for i in range(len(prices) - 1):
        if prices[i] + prices[i + 1] == budget:
            return i, i + 1
    return None


def brute(prices, budget):
    # Bản đối chiếu vét cạn: trả (i, j) đầu tiên có tổng bằng budget, hoặc None.
    for i in range(len(prices)):
        for j in range(i, len(prices)):
            if prices[i] + prices[j] == budget:
                return i, j
    return None


def is_valid(prices, budget, result):
    # True nếu result là một đáp án đúng.
    return result == brute(prices, budget)


def cross_check(func, cases):
    # Trả list số thứ tự (từ 1) của các bộ mà func trả kết quả không hợp lệ.
    wrong = []
    for k in range(len(cases)):
        prices, budget = cases[k]
        if not is_valid(prices, budget, func(prices, budget)):
            wrong.append(k + 1)
    return wrong


def summary(name, wrong):
    # Dòng tổng kết cho một hàm.
    if not wrong:
        return f"{name}: đạt mọi bộ"
    return f"{name}: sai ở bộ " + ", ".join(str(k) for k in wrong)


if __name__ == "__main__":
    cases = [([], 500), ([480], 960), ([480, 480], 960), ([150, 320, 480, 250, 600, 410], 730),
             ([400, 100, 500, 200], 600), ([100, 500, 300, 400], 500)]
    print(summary("find_hash", cross_check(find_hash, cases)))
    print(summary("adjacent_only", cross_check(adjacent_only, cases)))
```

Kết quả hiển thị trên Console:

```plaintext
find_hash: sai ở bộ 2, 3, 4, 5
adjacent_only: sai ở bộ 2, 3, 4, 5, 6
```

Đối chiếu với kết quả đúng: `find_hash` đáng lẽ đạt mọi bộ; `adjacent_only` chỉ sai ở bộ 6. Hai hàm cần kiểm tra không đổi, nên lỗi nằm trong chính bộ đối chiếu: `brute` và `is_valid`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Với bộ 2 (`[480]`, 960), `brute` hiện tại trả về gì? Chạy tay hai vòng lặp và chỉ ra dòng sai. Vì sao bản đối chiếu sai lại nguy hiểm hơn hàm cần kiểm tra sai?
- Với bộ 5 (`[400, 100, 500, 200]`, 600), `brute` trả cặp nào, `find_hash` trả cặp nào? Cả hai có đúng không? Dòng nào của `is_valid` làm `find_hash` bị báo sai?
- Viết ra bằng lời ba điều kiện để một cặp `(i, j)` là đáp án hợp lệ. Mỗi điều kiện loại được kết quả sai nào (cho một ví dụ mỗi điều kiện)?
- Khi không có cặp nào, vì sao `is_valid` vẫn phải gọi `brute`? Hàm cần kiểm tra trả `(0, 1)` cho list rỗng thì bị bắt ở nhánh nào?
- Sau khi sửa, `adjacent_only` chỉ sai ở bộ 6. Vì sao nó qua được bộ 4 và bộ 5? Nếu bỏ bộ 6 khỏi danh sách thì điều gì xảy ra?
- Đề xuất thêm hai bộ dữ liệu nhỏ để bắt một hàm trả vị trí theo thứ tự ngược `(j, i)` và một hàm ghép một giá với chính nó.
- Chi phí của `cross_check` với m bộ, mỗi bộ n giá; vì sao bộ đối chiếu chỉ dùng dữ liệu nhỏ?
- Ghi kết quả `cross_check` sau khi sửa với ba hàm: `find_hash`, `adjacent_only`, và một hàm luôn trả `None`.

**(2) Sửa lỗi**

- Sửa `brute` và `is_valid` trong `doi_chieu_ghep.py` đúng đặc tả. Không đổi tên hàm, tham số; không sửa `find_hash`, `adjacent_only`, `cross_check`, `summary`.
- Không sửa đoạn chạy thử.
- Chạy `python doi_chieu_ghep.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex07`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-07 rồi chép các tệp vào kho: `doi_chieu_ghep.py`, `test_doi_chieu_ghep.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `doi_chieu_ghep.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
