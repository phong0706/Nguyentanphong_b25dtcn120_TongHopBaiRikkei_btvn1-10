# Phân tích lỗi: công cụ kiểm tra dấu ngoặc mẫu tin nhắn Tiki

## 1. Tóm tắt

Mã cũ có ba lỗi độc lập, mỗi lỗi gây ra một triệu chứng trong phản ánh của nhóm nội dung:

| Lỗi | Vị trí | Triệu chứng |
|---|---|---|
| `matches` chỉ kiểm tra từng dấu có thuộc nhóm ngoặc hay không, không kiểm tra cặp | `matches` | `Mã {ma_giam]` được báo hợp lệ |
| `is_balanced` không kiểm tra ngăn xếp còn phần tử khi hết chuỗi | cuối hàm | `Đơn (dự kiến {ngay}` được báo hợp lệ |
| `is_balanced` gọi `pop()` khi ngăn xếp rỗng | dòng `top = stack.pop()` | Gặp dấu đóng thừa thì sập `IndexError`, các mẫu sau không được kiểm |

Ngoài ra, file cũ chạy vòng lặp kiểm tra ngay khi được import. Vì vậy `pytest` import `mau_tin` là chương trình sập trước khi chạy test.

## 2. Phân tích từng lỗi

### 2.1 `matches("{", "]")` trả về gì?

Mã cũ:

```python
return open_ch in "([{" and close_ch in ")]}"
```

Với `open_ch = "{"` và `close_ch = "]"`: `"{" in "([{"` là `True`, `"]" in ")]}"` là `True`, nên kết quả là **`True`**. Hàm chỉ kiểm tra xem mỗi dấu có thuộc nhóm ngoặc hay không, không kiểm tra hai dấu có tạo thành cặp hay không.

Sửa: dùng bảng ánh xạ, chỉ trả về `True` khi dấu đóng là dấu đóng tương ứng với dấu mở.

```python
CAC_CAP = {"(": ")", "[": "]", "{": "}"}
return CAC_CAP.get(open_ch) == close_ch
```

Kết quả với ba cặp đúng: `matches("(", ")")`, `matches("[", "]")`, `matches("{", "}")` đều `True`. Với mọi cặp còn lại, ví dụ `matches("{", "]")` và `matches("(", "]")`, kết quả là `False`.

### 2.2 Chạy tay `is_balanced("Đơn (dự kiến {ngay}")`

Chuỗi chỉ có 1 dấu mở `(` và 1 dấu mở `{`, không có dấu đóng nào mở ra cặp với `(`. Ghi lại ngăn xếp sau mỗi dấu ngoặc:

| Ký tự | Hành động | Ngăn xếp sau đó |
|---|---|---|
| `(` | push | `[(]` |
| `{` | push | `[(, {]` |
| `}` | pop `{`, khớp với `}` | `[(]` |
| (hết chuỗi) | không kiểm tra gì | `[(]` |

Hết chuỗi, ngăn xếp còn `(`. Hàm cũ không kiểm tra phần này và trả về **`True`**, tức "Hợp lệ". Đây là lỗi "quên kiểm tra ngăn xếp lúc hết chuỗi".

### 2.3 Chạy tay `is_balanced("Hoàn tiền) cho đơn {ma_don}")`

| Ký tự | Hành động | Ngăn xếp sau đó |
|---|---|---|
| `)` | pop trên ngăn xếp rỗng | **lỗi `IndexError`** |

Dòng gây lỗi là `top = stack.pop()`. Dấu `)` đầu tiên là dấu đóng thừa, không có dấu mở nào để khớp. Các ký tự sau (`{`, `}`) không bao giờ được xét vì hàm đã dừng.

Sửa: trước khi pop, kiểm tra ngăn xếp có rỗng không. Nếu rỗng thì trả về `False`.

```python
if not stack:
    return False
top = stack.pop()
```

Sau sửa, `is_balanced("Hoàn tiền) cho đơn {ma_don}")` trả về `False` ngay tại dấu `)` đầu tiên, và hàm không ném lỗi.

### 2.4 Ghép ba kiểu sai với ba dòng trong hàm đã sửa

Hàm sau khi sửa:

```python
def is_balanced(template):
    stack = []
    for ch in template:
        if ch in DAU_MO:
            stack.append(ch)
        elif ch in DAU_DONG:
            if not stack:                  # (A) đóng thừa
                return False
            top = stack.pop()
            if not matches(top, ch):       # (B) lệch cặp
                return False
    return not stack                       # (C) mở thừa
```

| Kiểu sai | Ví dụ | Dòng bắt được | Lý do |
|---|---|---|---|
| Đóng thừa | `Hoàn tiền)`, `)(` | (A) `if not stack` | Gặp dấu đóng khi không còn dấu mở chưa đóng. |
| Lệch cặp | `Mã {ma_giam]`, `([)]` | (B) `if not matches(top, ch)` | Dấu đóng không khớp dấu mở gần nhất. |
| Mở thừa | `Đơn (dự kiến {ngay}`, `(((` | (C) `return not stack` | Hết chuỗi mà ngăn xếp còn dấu mở. |

### 2.5 Số lần push, pop và Big-O

Gọi `n` là độ dài mẫu. Mỗi ký tự được xét đúng một lần. Với mỗi ký tự, hàm thực hiện nhiều nhất một `push` (nếu là dấu mở) hoặc nhiều nhất một `pop` (nếu là dấu đóng).

- Số lần `push` nhiều nhất bằng số dấu mở, tối đa `n` (mẫu toàn dấu mở).
- Số lần `pop` nhiều nhất bằng số dấu đóng, tối đa `n`.
- Tổng số lần `push` và `pop` không vượt quá `n`.

Độ phức tạp:
- Thời gian: **O(n)**. Mỗi ký tự được xét một lần, `in` trên chuỗi hằng số và `append`, `pop`, `dict.get` đều O(1).
- Bộ nhớ phụ: **O(n)** trong trường hợp xấu nhất (mẫu toàn dấu mở, ngăn xếp chứa n phần tử).

## 3. Bộ dữ liệu thử

| Chuỗi | Mô tả | Kết quả mong đợi | Lý do |
|---|---|---|---|
| `""` | Chuỗi rỗng | `True` | Không có ngoặc nào, hợp lệ. |
| `"([)]"` | Lệch cặp | `False` | `)` gặp `[` ở đỉnh ngăn xếp, không khớp. |
| `")("` | Đóng trước mở | `False` | `)` đầu tiên là đóng thừa. |
| `"{[(x)]}"` | Lồng sâu ba tầng | `True` | Mỗi tầng đóng đúng thứ tự LIFO. |
| `"((("` | Chỉ có dấu mở | `False` | Hết chuỗi, ngăn xếp còn 3 phần tử. |

Thêm hai mẫu từ đề bài:
- `"Mã {ma_giam] giảm 10%"` → `False` (lệch cặp).
- `"{[(]}"` → `False` (lệch cặp ở tầng giữa).

## 4. Đánh giá đề xuất: chỉ đếm dấu mở và dấu đóng

Đề xuất: nếu số dấu mở bằng số dấu đóng thì hợp lệ. Cách này **sai**. Hai mẫu phản ví dụ:

- `")("`: có 1 dấu mở và 1 dấu đóng, đếm bằng nhau, nhưng đóng trước mở nên sai.
- `"([)]"`: có 2 dấu mở và 2 dấu đóng, đếm bằng nhau, nhưng lệch cặp nên sai.
- `"Mã {ma_giam]"`: có 1 dấu mở và 1 dấu đóng, đếm bằng nhau, nhưng là lệch cặp nên sai. Đây đúng là mẫu đã lọt qua kiểm tra trong thực tế.

Đếm không đủ vì thứ tự và loại ngoặc quan trọng. Ngăn xếp giữ được cả hai thông tin đó.

## 5. Kết quả sau sửa

- `python mau_tin.py` in đúng năm dòng của đề:
  ```
  Hợp lệ | Chào {ten}, đơn [{ma_don}] đã giao (dự kiến {ngay}).
  Sai ngoặc | Mã {ma_giam] giảm 10%
  Sai ngoặc | Đơn (dự kiến {ngay}
  Sai ngoặc | Hoàn tiền) cho đơn {ma_don}
  Hợp lệ | Không có ngoặc
  ```
- `pytest -q`: 4 test đều đạt.
- Các hàm không ném lỗi với bất kỳ đầu vào nào. Một mẫu sai không làm công cụ dừng, nên mọi mẫu trong lô đều được kiểm.

## 6. Thay đổi so với mã cũ

- Đổi tên hàm, tham số: không đổi.
- `matches`: đổi từ kiểm tra nhóm sang kiểm tra cặp (bảng ánh xạ).
- `is_balanced`: thêm kiểm tra đóng thừa trước khi pop, thêm kiểm tra ngăn xếp còn lại ở cuối.
- Khối chạy thử được đặt trong `if __name__ == "__main__":`, để `pytest` import an toàn.