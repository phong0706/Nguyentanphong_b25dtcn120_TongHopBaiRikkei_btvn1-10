# Phân tích lỗi: hàng yêu cầu hỗ trợ tổng đài Tiki

## 1. Tóm tắt

Mã cũ dùng `deque` đúng kiểu dữ liệu nhưng lấy phần tử ở sai đầu. Ba thao tác `add`, `add_urgent`, `serve` đều thao tác trên cùng một đầu phải, nên hàng hoạt động như ngăn xếp (LIFO) thay vì hàng đợi (FIFO). Hệ quả là ba triệu chứng trưởng ca báo cáo:

| Triệu chứng | Nguyên nhân |
|---|---|
| Khách gọi sau cùng được phục vụ trước | `serve` lấy đầu phải (`pop`), đó là người đến sau cùng. |
| Yêu cầu gấp vẫn chờ sau mọi người | `add_urgent` dùng `append`, đẩy gấp xuống cuối hàng. |
| Hết người mà bấm "Phục vụ" thì sập | `serve` gọi `pop()` không kiểm tra hàng rỗng. |

Ngoài ra, file cũ chạy kịch bản ngay khi import nên pytest sẽ sập trước khi chạy test.

## 2. Phân tích

### 2.1 Chạy tay kịch bản với mã hiện tại

Ký hiệu `waiting` viết từ trái sang phải. Đầu trái là đầu cũ, đầu phải là đầu mới.

| Thao tác | Lệnh thực thi | `waiting` sau thao tác |
|---|---|---|
| add YC01 | `append` | `[YC01]` |
| add YC02 | `append` | `[YC01, YC02]` |
| add YC03 | `append` | `[YC01, YC02, YC03]` |
| add_urgent GAP1 | `append` | `[YC01, YC02, YC03, GAP1]` |
| serve (lượt 1) | `pop()` → GAP1 | `[YC01, YC02, YC03]` |
| serve (lượt 2) | `pop()` → YC03 | `[YC01, YC02]` |
| serve (lượt 3) | `pop()` → YC02 | `[YC01]` |
| add YC04 | `append` | `[YC01, YC04]` |
| serve (lượt 4) | `pop()` → YC04 | `[YC01]` |
| serve (lượt 5) | `pop()` → YC01 | `[]` |
| serve (lượt 6) | `pop()` trên hàng rỗng | **IndexError** |

Hàng đang hoạt động như **ngăn xếp (stack)**: cả thêm và lấy đều ở một đầu. Đúng ra phải là **hàng đợi (queue)**: thêm ở một đầu và lấy ở đầu kia.

### 2.2 Vì sao GAP1 được phục vụ đầu tiên, và thêm yêu cầu thường sau GAP1 thì sao?

GAP1 được `append` vào đầu phải, đúng vị trí `serve` lấy ra. Nó được phục vụ đầu tiên vì nó **đến sau cùng**, chứ không phải vì nó gấp. Mã cũ không có khái niệm ưu tiên.

Nếu thêm YC04 sau GAP1 (`add("YC04")`), YC04 nằm bên phải GAP1 nên sẽ được phục vụ **trước GAP1**. Ví dụ trong đề: sau ba lượt đầu, hàng còn `[YC01]`, thêm YC04 rồi phục vụ thì YC04 được lấy trước YC01. Đây đúng là hiện tượng "khách gọi sau cùng được phục vụ trước".

### 2.3 Sửa `serve` và `add_urgent`; hai yêu cầu gấp G1 rồi G2

Hai thao tác cần thay đổi:

- `add` giữ `append` (thêm vào cuối hàng).
- `add_urgent` đổi thành `appendleft` (thêm lên đầu hàng).
- `serve` đổi thành `popleft` (lấy người đứng đầu hàng).

Với G1 đến trước rồi G2 đến sau:
- `add_urgent("G1")` → `[G1]`
- `add_urgent("G2")` → `[G2, G1]`
- `serve()` lấy G2 trước, rồi đến G1.

Kết quả G2 trước G1 **đúng đặc tả**: "nhiều yêu cầu gấp thì cái đến sau đứng trước". Nhận xét: mã cũ cho G2 trước cũng là tình cờ, vì `pop` lấy đầu phải và G2 là phần tử cuối cùng được append. Với yêu cầu thường xen vào, mã cũ vẫn sai.

Tiêu chí kiểm chứng: với `add("A")`, `add("B")`, `add_urgent("G1")`, `add_urgent("G2")`, thứ tự phục vụ phải là `G2, G1, A, B`. Test `test_yeu_cau_gap_len_dau` kiểm tra đúng trường hợp này.

### 2.4 `serve` khi hàng rỗng: có nên ghi None vào `recent` không?

Không. `serve` kiểm tra hàng rỗng trước. Nếu rỗng thì trả `None` và **thoát ngay**, không `appendleft` vào `recent`. Lý do:
- `recent` ghi các yêu cầu đã được phục vụ thật. `None` không phải yêu cầu.
- Nếu ghi `None`, một lần bấm "Phục vụ" khi trống sẽ đẩy một yêu cầu thật ra khỏi `recent` (vì `maxlen=3`), làm trưởng ca mất thông tin.

Ví dụ: `recent` đang là `[A]`, gọi `serve()` khi rỗng. Nếu ghi `None`, `recent` thành `[None, A]`, `recent_list()` trả về `[None, A]`. Không ghi thì vẫn là `[A]`.

### 2.5 `recent` với `appendleft` và `maxlen=3`

`recent` dùng `appendleft` nên đầu trái luôn là mới nhất. Khi `recent` đã đủ 3 phần tử và có thêm phần tử, `deque(maxlen=3)` **tự bỏ phần tử ở đầu phải**, tức phần tử cũ nhất. Bảng minh họa:

| Thêm | `recent` sau thao tác |
|---|---|
| A | `[A]` |
| B | `[B, A]` |
| C | `[C, B, A]` |
| D | `[D, C, B]`, A bị bỏ |
| E | `[E, D, C]`, B bị bỏ |

Vì vậy `recent_list()` trả về `list(self.recent)` đã đúng, không cần đổi.

Nếu đổi sang `append` (thêm vào đầu phải), đầu phải là mới nhất và `maxlen` sẽ tự bỏ đầu trái (cũ nhất). Khi đó `recent_list()` phải đảo lại: `list(reversed(self.recent))`. Mã hiện tại giữ `appendleft` để không phải đổi.

## 3. Bộ dữ liệu thử

| # | Tình huống | Thao tác | Kết quả mong đợi |
|---|---|---|---|
| 1 | Hàng rỗng | `serve()`, `recent_list()` | `None`, `[]` |
| 2 | Chỉ có yêu cầu gấp | `add_urgent(G1)`, `add_urgent(G2)`, `add_urgent(G3)`, serve ×3 | `G3, G2, G1` |
| 3 | Phục vụ 5 lượt | `add` A..E, serve ×5, `recent_list()` | `A, B, C, D, E`; `recent` = `[E, D, C]` |
| 4 | Xen kẽ thêm và phục vụ | `add(A)`, `add(B)`, serve, `add_urgent(G)`, serve, `add(C)`, serve ×3 | `A, G, B, C, None`; `recent` = `[C, B, G]` |

Ghi chú bộ 4: sau lượt serve thứ ba (B), `recent` là `[B, G, A]`. Lượt serve thứ tư (C) đẩy A ra, thành `[C, B, G]`. Lượt serve thứ năm trả `None`, không thay đổi `recent`.

## 4. Big-O sau khi sửa

| Thao tác | Thời gian | Bộ nhớ phụ | Ghi chú |
|---|---|---|---|
| `add(code)` | O(1) | O(1) | `append` ở đầu phải. |
| `add_urgent(code)` | O(1) | O(1) | `appendleft` ở đầu trái. |
| `serve()` | O(1) | O(1) | `popleft` và `appendleft` vào `recent` (tối đa 3 phần tử). |
| `recent_list()` | O(1) | O(1) | Tối đa 3 phần tử. |

Ba thao tác `add`, `add_urgent`, `serve` đều chạm đầu deque, và `deque` cho phép thao tác hai đầu O(1). Không cần danh sách Python nào.

## 5. Kết quả sau sửa

- `python tong_dai.py` in đúng ba dòng của đề:
  ```
  Phục vụ: ['GAP1', 'YC01', 'YC02']
  Phục vụ: YC03 YC04 None
  3 yêu cầu gần nhất: ['YC04', 'YC03', 'YC02']
  ```
- `pytest -q`: 4 test đều đạt.
- `serve()` trên hàng rỗng trả `None` và không làm sập chương trình.

## 6. Thay đổi so với mã cũ

- Tên lớp, phương thức, thuộc tính: không đổi. Vẫn dùng `deque`.
- `add_urgent`: `append` → `appendleft`.
- `serve`: `pop()` → `popleft()`, thêm kiểm tra hàng rỗng.
- `recent`, `recent_list`: không đổi.
- Kịch bản chạy thử đặt trong `if __name__ == "__main__":`.