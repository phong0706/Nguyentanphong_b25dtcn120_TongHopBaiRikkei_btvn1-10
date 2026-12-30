# Lỗi tổng đài tra đơn của khách thiếu đơn và báo IndexError ở GHN

### 1. Bối cảnh nghiệp vụ

![Khách có ba đơn, màn hình tổng đài chỉ hiện một; tra khách cuối list thì báo lỗi.](minh_hoa.png)

*Khách có ba đơn, màn hình tổng đài chỉ hiện một; tra khách cuối list thì báo lỗi.*

Bạn là kỹ sư phần mềm trong nhóm chăm sóc khách hàng của Giao Hàng Nhanh (GHN).

Khi khách gọi tổng đài, nhân viên nhập **mã khách** để xem mọi đơn của khách trong ngày. Hệ thống giữ list đơn dạng tuple `(mã khách, mã đơn)`, **đã xếp tăng dần theo mã khách**; một khách có thể có nhiều đơn đứng liền nhau. Mã khách dạng `"KH"` cộng hai chữ số.

Nhóm dùng biến thể tìm kiếm nhị phân của Lesson 04:

- `insert_position(keys, target)`: vị trí chèn, tức **chỉ số nhỏ nhất** `i` có `keys[i] >= target`; mọi phần tử đều nhỏ hơn thì trả `len(keys)`. Giải thuật: B1 `lo = 0`, `hi = len(keys) - 1`, `ket_qua = len(keys)`; B2 `lo > hi` thì trả `ket_qua`; B3 tính `mid`, `keys[mid] >= target` thì ghi `ket_qua = mid` rồi tìm tiếp bên trái, `hi = mid - 1`; B4 ngược lại `lo = mid + 1`, quay lại B2. **Không có nhánh dừng khi bằng nhau.**
- `orders_of(orders, customer)`: lấy list `keys` các mã khách, tìm vị trí chèn của `customer`, rồi đi sang phải lấy mã đơn **chừng nào còn trong list và mã khách còn bằng** `customer`. Khách không có đơn thì trả list rỗng.

Kịch bản kiểm tra (đoạn cuối tệp): 7 đơn của 4 khách; khách `KH03` có ba đơn, khách `KH07` có hai đơn ở cuối list, khách `KH04` không có đơn. Tra lần lượt `KH03`, `KH01`, `KH04`, `KH07`.

Kết quả đúng cần hiển thị:

```plaintext
KH03 -> ['GH10047', 'GH10052', 'GH10088']
KH01 -> ['GH10021']
KH04 -> []
KH07 -> ['GH10160', 'GH10194']
```

### 2. Vấn đề hiện tại

Tổng đài viên phản ánh:

- Khách `KH03` gọi hỏi ba đơn, màn hình chỉ hiện đơn `GH10088`; hai đơn đầu của khách bị thiếu, nhân viên trả lời sai.
- Tra khách `KH07`, màn hình báo lỗi `IndexError` rồi đóng.
- Tra `KH01` (một đơn) và `KH04` (không có đơn) đều đúng, nên đợt kiểm thử trước báo đạt.

Nhắc lại kiến thức (Lesson 04):

- Hàm tìm nhị phân của Lesson 02 dừng ngay khi gặp một phần tử bằng `target`, **bất kể đó là phần tử thứ mấy** trong nhóm bằng nhau.
- Vị trí chèn không dừng khi gặp: ghi `ket_qua = mid` rồi **tìm tiếp bên trái**, nên luôn ra vị trí đầu tiên.
- Vị trí chèn có thể bằng `len(keys)`, và đi sang phải có thể vượt cuối list: phải kiểm tra `i < len(keys)` **trước** khi đọc `keys[i]`.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `don_cua_khach.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def insert_position(keys, target):
    # Vị trí chèn: chỉ số nhỏ nhất i có keys[i] >= target, hoặc len(keys); keys đã xếp tăng dần.
    lo = 0
    hi = len(keys) - 1
    ket_qua = len(keys)
    while lo <= hi:
        mid = (lo + hi) // 2
        if keys[mid] == target:
            return mid
        if keys[mid] > target:
            ket_qua = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ket_qua


def orders_of(orders, customer):
    # List mã đơn của khách, theo thứ tự trong orders (list (mã khách, mã đơn) đã xếp theo mã khách).
    keys = [o[0] for o in orders]
    i = insert_position(keys, customer)
    result = []
    while keys[i] == customer:
        result.append(orders[i][1])
        i += 1
    return result


if __name__ == "__main__":
    orders = [("KH01", "GH10021"), ("KH03", "GH10047"), ("KH03", "GH10052"), ("KH03", "GH10088"),
              ("KH05", "GH10113"), ("KH07", "GH10160"), ("KH07", "GH10194")]
    for customer in ["KH03", "KH01", "KH04", "KH07"]:
        print(customer, "->", orders_of(orders, customer))
```

Kết quả hiển thị trên Console:

```plaintext
KH03 -> ['GH10088']
KH01 -> ['GH10021']
KH04 -> []
Traceback (most recent call last):
  ...
    while keys[i] == customer:
IndexError: list index out of range
```

Đối chiếu với kết quả đúng: khách `KH03` thiếu hai đơn đầu; tra `KH07` làm chương trình dừng với `IndexError`. Hai lần tra `KH01`, `KH04` đúng. List đơn đã xếp theo mã khách, nên lỗi nằm trong hai hàm.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `insert_position(keys, "KH03")` của mã hiện tại: ghi từng vòng `lo`, `hi`, `mid`, `keys[mid]`, `ket_qua` và quyết định. Kết quả là mấy, đúng phải là mấy?
- Dòng nào làm khách `KH03` thiếu hai đơn? Lỗi trái với bước nào của giải thuật? Vì sao tra `KH01` vẫn đúng?
- Chạy tay `orders_of(orders, "KH07")` của mã hiện tại: ghi `i`, `keys[i]` mỗi vòng `while` và chỉ ra lần đọc gây `IndexError`.
- Vì sao lỗi `IndexError` chỉ xảy ra với khách có đơn ở **cuối** list? Viết lại điều kiện `while` cho đúng và giải thích vì sao thứ tự hai vế quan trọng.
- Chạy tay `insert_position(keys, "KH03")` của bản đã sửa: ghi các vòng như câu 1.
- Với n đơn và khách có k đơn, `orders_of` sau khi sửa tốn bao nhiêu bước? So với duyệt cả list.
- Nếu thêm hàm đếm số đơn của khách mà không đi sang phải từng đơn, bạn dùng hai lần tìm nhị phân nào? Nêu công thức.
- Ghi năm bộ dữ liệu thử: list rỗng; khách nhỏ hơn mọi mã; khách lớn hơn mọi mã; khách có nhiều đơn ở giữa; khách có nhiều đơn ở cuối. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `insert_position` và `orders_of` trong `don_cua_khach.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng module `bisect`, `index()`, `count()`.
- Không sửa đoạn chạy thử.
- Chạy `python don_cua_khach.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 4 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex07`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-07 rồi chép các tệp vào kho: `don_cua_khach.py`, `test_don_cua_khach.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `don_cua_khach.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
