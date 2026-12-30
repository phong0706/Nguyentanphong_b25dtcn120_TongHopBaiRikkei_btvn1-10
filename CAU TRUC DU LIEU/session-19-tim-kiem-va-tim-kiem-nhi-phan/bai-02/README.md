# Lỗi kiện mới nhập kho quét lại báo "không có" ở bưu cục GHN

### 1. Bối cảnh nghiệp vụ

![Kiện vừa nhập kho quét lại thì báo không có, có kiện lại hiện hai lần trên list giao.](minh_hoa.png)

*Kiện vừa nhập kho quét lại thì báo không có, có kiện lại hiện hai lần trên list giao.*

Bạn là kỹ sư phần mềm trong nhóm ứng dụng bưu cục của Giao Hàng Nhanh (GHN).

Bưu cục Thủ Đức giữ list **mã vận đơn** cần giao trong ngày, **đã xếp tăng dần** (mã dạng `"GH"` cộng năm chữ số, cùng độ dài). Máy quét kiểm tra kiện bằng `has_code(codes, code)` (có sẵn, tìm nhị phân bằng `bisect_left` như Lesson 04), nên list phải **luôn tăng dần**.

Trong ngày, kiện mới đến liên tục: kiện chuyển hoàn từ bưu cục khác, kiện khách gửi bổ sung. Nhóm cần hàm `add_code(codes, code)` theo đặc tả:

- Đầu vào: list mã đã xếp tăng dần (có thể rỗng) và mã mới.
- Xử lý: **chèn đúng vị trí** để list vẫn tăng dần; **mã đã có thì không thêm** (một kiện chỉ giao một lần).
- Đầu ra: `True` nếu đã thêm, `False` nếu mã đã có. Hàm sửa trực tiếp list `codes`.
- Giải thuật: B1 tìm vị trí chèn `i = bisect_left(codes, code)`; B2 nếu `i < len(codes)` và `codes[i] == code` thì trả `False`; B3 chèn `code` vào vị trí `i`, trả `True`.

Kịch bản kiểm tra (đoạn cuối tệp): list sáng có 4 mã; trong ngày đến lần lượt `GH10052`, `GH10199`, `GH10047` (bưu cục khác gửi trùng), `GH10005`. In kết quả từng lần thêm, list sau cùng, rồi kiểm tra bốn mã bằng `has_code`.

Kết quả đúng cần hiển thị:

```plaintext
Thêm GH10052 -> True
Thêm GH10199 -> True
Thêm GH10047 -> False
Thêm GH10005 -> True
List giao: ['GH10005', 'GH10021', 'GH10047', 'GH10052', 'GH10088', 'GH10160', 'GH10199']
Có GH10052 ? True
Có GH10005 ? True
Có GH10047 ? True
Có GH10100 ? False
```

### 2. Vấn đề hiện tại

Nhân viên bưu cục phản ánh:

- Kiện `GH10052` và `GH10005` vừa nhập kho, quét lại thì máy báo "không có"; kiện bị để lại kho.
- Kiện `GH10047` xuất hiện hai lần trên list giao, tài xế bị giao hai lần cùng một kiện.
- Kiểm thử trước chỉ thêm mã lớn hơn mọi mã đang có, máy quét đều báo đúng, nên lỗi lọt ra bản phát hành.

Nhắc lại kiến thức (Lesson 01, Lesson 04):

- Tìm kiếm nhị phân chỉ đúng khi list **tăng dần**; `append` đặt phần tử mới ở cuối nên có thể phá thứ tự, và hàm tìm trả sai mà **không báo lỗi**.
- Vị trí chèn `bisect_left(codes, code)` cho biết chèn ở đâu để giữ thứ tự; nếu tại đó đúng là `code` thì mã đã có.
- `list.insert` dời các phần tử phía sau sang phải nên mỗi lần chèn tốn O(n), còn tìm vị trí chỉ tốn khoảng log n bước.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `nap_ma.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
from bisect import bisect_left


def has_code(codes, code):
    # Tìm nhị phân trên list đã xếp tăng dần: True nếu code có trong codes.
    i = bisect_left(codes, code)
    return i < len(codes) and codes[i] == code


def add_code(codes, code):
    # Thêm code vào list giao hôm nay. Trả True nếu đã thêm.
    codes.append(code)
    return True


if __name__ == "__main__":
    codes = ["GH10021", "GH10047", "GH10088", "GH10160"]
    for code in ["GH10052", "GH10199", "GH10047", "GH10005"]:
        print("Thêm", code, "->", add_code(codes, code))
    print("List giao:", codes)
    for code in ["GH10052", "GH10005", "GH10047", "GH10100"]:
        print("Có", code, "?", has_code(codes, code))
```

Kết quả hiển thị trên Console:

```plaintext
Thêm GH10052 -> True
Thêm GH10199 -> True
Thêm GH10047 -> True
Thêm GH10005 -> True
List giao: ['GH10021', 'GH10047', 'GH10088', 'GH10160', 'GH10052', 'GH10199', 'GH10047', 'GH10005']
Có GH10052 ? False
Có GH10005 ? False
Có GH10047 ? True
Có GH10100 ? False
```

Đối chiếu với kết quả đúng: list sau cùng không còn tăng dần và có hai lần `GH10047`; `has_code` báo sai hai mã dù chúng có trong list. Hàm `has_code` không đổi so với bản đúng, nên lỗi nằm ở cách `add_code` đưa mã vào list.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Ghi list `codes` sau từng lần gọi `add_code` của mã hiện tại trong kịch bản.
- Chạy tay `has_code(codes, "GH10052")` trên list cuối của mã hiện tại: ghi các vòng tìm (hoặc giá trị `bisect_left` trả về) và giải thích vì sao kết quả là `False`.
- Vì sao đợt kiểm thử trước (chỉ thêm mã lớn hơn mọi mã đang có) không lộ lỗi? Lỗi này trái với điều kiện nào của tìm kiếm nhị phân?
- Dòng nào làm `GH10047` có hai lần? Đặc tả yêu cầu gì?
- Chạy tay bản đã sửa khi thêm `GH10047`: ghi `i`, `codes[i]` và giá trị trả về.
- So sánh hai cách giữ list tăng dần: chèn đúng vị trí, và `append` rồi `sort()` mỗi lần thêm. Chi phí mỗi lần thêm của từng cách là bao nhiêu theo n?
- Độ phức tạp thời gian của `add_code` sau khi sửa: tìm vị trí tốn bao nhiêu, chèn tốn bao nhiêu?
- Ghi bốn bộ dữ liệu thử: list rỗng; chèn ở đầu; chèn ở cuối; mã trùng. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `add_code` trong `nap_ma.py` đúng đặc tả. Không đổi tên hàm, tham số; không sửa `has_code`; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python nap_ma.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 4 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex02`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-02 rồi chép các tệp vào kho: `nap_ma.py`, `test_nap_ma.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `nap_ma.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
