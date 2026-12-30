# Lỗi công cụ đối chiếu làm lọt một hàm sai ở KiotViet

### 1. Bối cảnh nghiệp vụ

![Công cụ đối chiếu báo 0 bộ sai cho một hàm xếp lại danh sách mã; phiếu kiểm kho in sai thứ tự quét.](minh_hoa.png)

*Công cụ đối chiếu báo 0 bộ sai cho một hàm xếp lại danh sách mã; phiếu kiểm kho in sai thứ tự quét.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Khi kiểm kho, nhân viên quét mã vạch từng món; một mã có thể bị quét nhiều lần. Phiếu kiểm kho cần danh sách mã **không lặp, theo đúng thứ tự quét đầu tiên**. Bản `unique_brute` đọc là thấy đúng nhưng chậm; một đồng nghiệp viết `unique_fast` nhanh hơn và cần được kiểm tra bằng **kiểm thử đối chiếu** (Lesson 02). Nhóm có hai hàm công cụ, đặc tả:

- `compare(fast, brute, cases)`: chạy hai hàm trên từng bộ dữ liệu; trả `(số thứ tự, bộ dữ liệu)` của bộ **đầu tiên** làm hai kết quả khác nhau, số thứ tự **đếm từ 1**, bộ dữ liệu là **dữ liệu gốc**; không có bộ nào thì trả `None`.
- `count_failures(fast, brute, cases)`: số bộ làm hai kết quả khác nhau.
- Hàm đang kiểm thử có thể **sửa danh sách được truyền vào**. Vì vậy mỗi hàm phải nhận **một bản sao riêng** của bộ dữ liệu, và các bộ trong `cases` phải còn nguyên sau khi đối chiếu.

Kịch bản kiểm tra (đoạn cuối tệp): sáu bộ dữ liệu nhỏ thuộc các nhóm biên; đối chiếu `unique_fast` rồi `unique_fixed` với `unique_brute`, cuối cùng in lại `CASES`.

Kết quả đúng cần hiển thị:

```plaintext
(5, [4, 1, 4, 2])
2
None
0
[[], [5], [3, 3, 3], [1, 2, 4], [4, 1, 4, 2], [2, 1]]
```

### 2. Vấn đề hiện tại

Nhóm kiểm thử phản ánh:

- Đối chiếu báo `None` và 0 bộ sai, nên `unique_fast` được đưa lên bản chính thức. Hôm sau cửa hàng báo phiếu kiểm kho liệt kê mã theo thứ tự tăng dần, không theo thứ tự quét.
- Sau một lần đối chiếu, chính bảng `CASES` bị đổi: bộ `[4, 1, 4, 2]` thành `[1, 2, 4, 4]`.
- Khi thử với một bảng khác, số thứ tự của bộ sai lệch một đơn vị so với bảng.

Nhắc lại kiến thức (Lesson 02 và Lesson 03):

- Kiểm thử đối chiếu chạy hàm cần kiểm tra và hàm vét cạn trên **cùng dữ liệu** rồi so hai kết quả.
- Hàm có **tác dụng phụ** sửa danh sách đầu vào thì hàm chạy sau nhận một danh sách khác. Mỗi hàm phải nhận một bản sao `list(data)`.
- Bộ sai phải được ghi lại đúng như lúc sinh ra, để chạy lại và thu nhỏ.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `doi_chieu_ma_hang.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def unique_brute(codes):
    # Có sẵn. Bản đối chứng: bỏ mã lặp, giữ thứ tự quét đầu tiên; không sửa codes.
    result = []
    for code in codes:
        if code not in result:
            result.append(code)
    return result


def unique_fast(codes):
    # Có sẵn. Bản đang kiểm thử, còn lỗi: KHÔNG sửa hàm này.
    codes.sort()
    result = []
    for code in codes:
        if not result or code != result[-1]:
            result.append(code)
    return result


def unique_fixed(codes):
    # Có sẵn. Bản đã sửa: ghi nhớ mã đã gặp bằng tập hợp.
    seen = set()
    result = []
    for code in codes:
        if code not in seen:
            seen.add(code)
            result.append(code)
    return result


def compare(fast, brute, cases):
    # Trả (số thứ tự từ 1, bộ dữ liệu gốc) của bộ đầu tiên làm hai hàm khác nhau; không có thì None.
    for number, data in enumerate(cases):
        if fast(data) != brute(data):
            return number, data
    return None


def count_failures(fast, brute, cases):
    # Số bộ dữ liệu làm hai hàm cho kết quả khác nhau.
    count = 0
    for data in cases:
        if fast(data) != brute(data):
            count += 1
    return count


CASES = [[], [5], [3, 3, 3], [1, 2, 4], [4, 1, 4, 2], [2, 1]]

if __name__ == "__main__":
    print(compare(unique_fast, unique_brute, CASES))
    print(count_failures(unique_fast, unique_brute, CASES))
    print(compare(unique_fixed, unique_brute, CASES))
    print(count_failures(unique_fixed, unique_brute, CASES))
    print(CASES)
```

Kết quả hiển thị trên Console:

```plaintext
None
0
None
0
[[], [5], [3, 3, 3], [1, 2, 4], [1, 2, 4, 4], [1, 2]]
```

Đối chiếu với kết quả đúng: `unique_fast` phải bị bắt ở bộ số 5 và sai 2 bộ, nhưng mã hiện tại báo không có bộ sai; bảng `CASES` in ra cuối cùng đã bị xếp lại. Ba hàm `unique_...` là dữ liệu thử, lỗi cần sửa nằm trong `compare` và `count_failures`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `fast(data) != brute(data)` của mã hiện tại với `data = [4, 1, 4, 2]`: ghi giá trị của `data` trước lời gọi, sau khi `unique_fast` chạy, và kết quả của từng hàm. Vì sao hai kết quả bằng nhau?
- Lỗi của `unique_fast` so với yêu cầu nghiệp vụ là gì? Bộ dữ liệu nhỏ nhất trong `CASES` làm lộ lỗi đó là bộ nào?
- Sửa lời gọi hai hàm thế nào để mỗi hàm nhận dữ liệu như lúc đầu? Vì sao sao chép cho một hàm là chưa đủ?
- Vì sao sau khi đối chiếu, bảng `CASES` bị đổi? Điều này gây khó gì cho lần đối chiếu sau?
- Số thứ tự của bộ sai hiện đếm từ mấy? Sửa ở đâu?
- Sau khi sửa, hai bộ nào làm `unique_fast` sai? Vì sao bốn bộ còn lại không làm lộ lỗi?
- Ghi năm bộ thử cho `compare`: bảng rỗng; không có bộ sai; bộ sai nằm đầu bảng; bộ sai nằm cuối bảng; hàm thứ hai sửa dữ liệu. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `compare` và `count_failures` trong `doi_chieu_ma_hang.py` đúng đặc tả. Không đổi tên hàm, tham số.
- Không sửa ba hàm `unique_brute`, `unique_fast`, `unique_fixed`, bảng `CASES` và đoạn chạy thử.
- Chạy `python doi_chieu_ma_hang.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 6 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex03`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-03 rồi chép các tệp vào kho: `doi_chieu_ma_hang.py`, `test_doi_chieu_ma_hang.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `doi_chieu_ma_hang.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
