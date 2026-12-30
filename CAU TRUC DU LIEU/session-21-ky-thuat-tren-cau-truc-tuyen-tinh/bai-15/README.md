# Phản biện mã do AI viết: gộp danh sách khách của hai đại lý trên iVIVU

### 1. Bối cảnh & Vấn đề

![Nhóm nhận hai hàm gộp danh sách khách do AI viết; ba test đều xanh nhưng chưa ai thử dữ liệu chép từ Excel.](minh_hoa.png)

*Nhóm nhận hai hàm gộp danh sách khách do AI viết; ba test đều xanh nhưng chưa ai thử dữ liệu chép từ Excel.*

Bạn là kỹ sư phần mềm trong nhóm đặt phòng đoàn của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Một đoàn lớn thường do **hai đại lý** cùng bán. Trước ngày khởi hành, mỗi đại lý gửi một danh sách **mã khách** (chép từ Excel, mỗi dòng một mã). Điều phối viên cần:

- **Danh sách gộp** để in thẻ nhận phòng: mỗi khách một dòng, theo **thứ tự xuất hiện đầu tiên** (đại lý thứ nhất trước).
- **Số khách có ở cả hai danh sách** để đối soát hoa hồng: mỗi khách chỉ đếm **một lần**, dù một đại lý chép lặp mã đó nhiều lần.
- Mã khách **không phân biệt chữ hoa, chữ thường và khoảng trắng hai đầu**: `" kh11"` và `"KH11"` là một khách; kết quả dùng mã đã chuẩn hóa (bỏ khoảng trắng, chữ hoa).
- Đoàn hội nghị có tới 60.000 mã mỗi danh sách; mỗi hàm phải xong trong 2 giây.

Một bạn trong nhóm nhờ trợ lý AI viết hai hàm. Đây là bài **phản biện mã do AI sinh** (mức AI-2): mã chạy được, ba test đi kèm đều xanh, nhưng bạn phải tự tìm dữ liệu làm lộ lỗi, sửa, và chứng minh bằng số đo.

### 2. Mã do AI sinh

Tệp `gop_khach_ai.py` trong thư mục khởi đầu:

```python
def merge_guests(first, second):
    """Gộp hai danh sách mã khách, bỏ mã trùng, giữ thứ tự xuất hiện đầu tiên."""
    result = []
    for code in first + second:
        if code not in result:
            result.append(code)
    return result


def count_shared(first, second):
    """Số khách có mặt ở cả hai danh sách."""
    count = 0
    for code in first:
        if code in second:
            count += 1
    return count


def summary(first, second):
    """Dòng tổng kết cho điều phối viên đoàn."""
    return f"Gộp: {len(merge_guests(first, second))} khách | Trùng giữa hai đại lý: {count_shared(first, second)}"


if __name__ == "__main__":
    first = ["KH07", "KH11", "KH20", "KH07"]
    second = ["KH11", "KH35", "KH20"]
    print(merge_guests(first, second))
    print(count_shared(first, second))
    print(summary(first, second))
```

Lời giải thích AI gửi kèm: "Toán tử `in` của Python được tối ưu sẵn nên tra rất nhanh. Mỗi hàm chỉ có một vòng lặp, vì vậy độ phức tạp là O(n). Mã khách do hệ thống sinh nên luôn đúng định dạng, không cần xử lý thêm."

Ba test trong `test_gop_khach_ai.py`: gộp cơ bản; đếm khách chung; danh sách rỗng. Kết quả `pytest -q`: `3 passed in 0.01s`. Chạy đoạn cuối tệp:

```plaintext
['KH07', 'KH11', 'KH20', 'KH35']
2
Gộp: 4 khách | Trùng giữa hai đại lý: 2
```

### 3. Các hướng cần kiểm chứng

Đề không cho biết tình huống nào làm lộ lỗi; bạn phải tự chạy tay hoặc chạy thử để biết.

**Hướng 1 — Dữ liệu chép từ Excel:** mã có khoảng trắng ở đầu hoặc cuối, mã viết thường, cùng một khách viết hai kiểu ở hai danh sách.

**Hướng 2 — Mã lặp trong một danh sách:** một đại lý chép lặp một mã; mã lặp đó có hoặc không có ở danh sách kia.

**Hướng 3 — Chi phí thật của `in`:** `code not in result` với `result` là list tốn bao nhiêu phép so khi list có m phần tử? Đo thời gian `merge_guests` bằng `timeit` với 2.000, 4.000, 8.000 mã mỗi danh sách: khi n gấp đôi, thời gian gấp mấy? Con số đó khớp với O(n) hay O(n²)?

**Hướng 4 — So với một cách làm khác:** theo Lesson 03, cấu trúc nào trả lời câu hỏi "đã gặp chưa" trong thời gian trung bình O(1)?

### 4. Yêu cầu

Với vai trò người duyệt mã, bạn phải thực hiện đầy đủ bốn phần sau:

**(1) Tìm dữ liệu làm lộ lỗi**

- Theo các hướng ở mục 3, tự nghĩ ra **ít nhất 6 bộ dữ liệu thử**. Với mỗi bộ: dự đoán kết quả đúng trước, rồi chạy mã của AI và ghi kết quả.
- Ghi vào bảng trong `PHAN_TICH.md`. Các bộ dữ liệu và số đo phải làm lộ **cả 3 lỗi** của mã AI (hai lỗi kết quả, một lỗi hiệu năng).

**(2) Phân tích (viết vào `PHAN_TICH.md`)**

- Với mỗi lỗi: dòng lệnh gây lỗi, nguyên nhân, và dữ liệu ngắn nhất làm lộ lỗi.
- Bảng số đo `timeit` của mã AI ở n = 2.000, 4.000, 8.000 (ghi phiên bản Python và máy đo) và tỉ lệ khi n gấp đôi; ước lượng thời gian với 60.000 mã.
- Đánh giá từng câu trong lời giải thích của AI: câu nào đúng, câu nào sai, vì sao. Vì sao cả ba test đều xanh?
- Điền bảng **"Nhật ký giữ – sửa – loại bỏ"**: phần nào trong mã của AI bạn giữ, phần nào sửa, phần nào bỏ, kèm lý do.

**(3) Sửa mã (trong `gop_khach_ai.py`)**

- Sửa `merge_guests` và `count_shared` để hết mọi lỗi bạn tìm được; không đổi tên hàm, tham số, chuỗi của `summary`; được thêm hàm phụ (ví dụ hàm chuẩn hóa mã).
- Mỗi hàm duyệt mỗi danh sách một lượt, ghi nhớ bằng tập hợp hoặc từ điển; không dùng `collections`; không đổi hai list đầu vào.

**(4) Kiểm chứng sau khi sửa**

- Chạy lại toàn bộ bộ dữ liệu thử ở phần (1), ghi vào cột "Sau khi sửa". Mọi dòng phải đúng.
- Đo lại bằng `timeit` ở ba cỡ dữ liệu như trên và với 60.000 mã mỗi danh sách; ghi vào bảng số đo.
- `pytest -q` vẫn xanh cả 3 test của AI.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex15`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-15 rồi chép các tệp vào kho: `gop_khach_ai.py`, `test_gop_khach_ai.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `gop_khach_ai.py`.
4. Mức AI của bài: AI-2 (được dùng AI để hỏi, giải thích; mọi kết luận phải tự kiểm chứng bằng chạy thật).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
