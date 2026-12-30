# Phản biện mã do AI viết: báo cáo số đơn theo khung giờ của GHN

### 1. Bối cảnh & Vấn đề

![Nhóm nhận hàm đếm đơn theo khung giờ do AI viết; ba test đều xanh nhưng chưa ai thử khung sau đơn cuối.](minh_hoa.png)

*Nhóm nhận hàm đếm đơn theo khung giờ do AI viết; ba test đều xanh nhưng chưa ai thử khung sau đơn cuối.*

Bạn là kỹ sư phần mềm trong nhóm báo cáo vận hành của Giao Hàng Nhanh (GHN).

Báo cáo **số đơn theo khung giờ** của bưu cục dùng list giờ tạo đơn dạng `"HH:MM"`, **đã xếp tăng dần**, và quy ước:

- Khung `[start, end)` **gồm** giờ bắt đầu, **không gồm** giờ kết thúc: đơn tạo đúng 09:15 thuộc khung bắt đầu từ 09:15, không thuộc khung kết thúc lúc 09:15.
- Các khung liền nhau phủ cả buổi thì cộng lại phải bằng tổng số đơn.
- Khung ngược (`start > end`) không có đơn nào: trả 0.
- Không duyệt từng đơn: bưu cục lớn có hàng trăm nghìn đơn, báo cáo tính hàng nghìn khung.

Một bạn trong nhóm nhờ trợ lý AI viết `count_between(times, start, end)` bằng **tìm kiếm nhị phân tự viết** (biến thể đoạn nửa mở, khác chút với cách `lo`, `hi` gồm cả hai đầu của Lesson 02). Đây là bài **phản biện mã do AI sinh** (mức AI-2): mã chạy được, ba test đi kèm đều xanh, nhưng bạn phải tự tìm dữ liệu làm lộ lỗi, sửa, rồi đề xuất một giải pháp thứ hai.

### 2. Mã do AI sinh

Tệp `dem_don_ai.py` trong thư mục khởi đầu:

```python
def lower(a, x):
    """Số phần tử của a (đã xếp tăng dần) nhỏ hơn x."""
    lo = 0
    hi = len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper(a, x):
    """Số phần tử của a (đã xếp tăng dần) nhỏ hơn hoặc bằng x."""
    lo = 0
    hi = len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def count_between(times, start, end):
    """Số đơn có giờ tạo trong [start, end): gồm start, không gồm end."""
    return upper(times, end) - lower(times, start)


if __name__ == "__main__":
    times = ["07:05", "07:30", "08:45", "09:15", "10:40"]
    for start, end in [("07:00", "09:00"), ("09:00", "11:00"), ("07:30", "09:15")]:
        print(start, "-", end, ":", count_between(times, start, end))
```

Lời giải thích AI gửi kèm: "Hai hàm `lower`, `upper` là tìm nhị phân chuẩn với `lo < hi`, đã chạy đúng ở ba test. Số đơn trong khung bằng số đơn không quá `end` trừ số đơn trước `start`, nên đơn ở biên được tính đủ. Khung ngược hiếm khi xảy ra nên không cần xử lý."

Ba test trong `test_dem_don_ai.py`: khung giữa buổi; khung 08:00 – 10:00; khung trước đơn đầu tiên. Kết quả `pytest -q`: `3 passed in 0.00s`. Chạy đoạn cuối tệp:

```plaintext
07:00 - 09:00 : 3
09:00 - 11:00 : 1
07:30 - 09:15 : 3
```

Hãy tự đếm tay số đơn của ba khung trên list `07:05, 07:30, 08:45, 09:15, 10:40` trước khi tin dòng in ra.

### 3. Các hướng cần kiểm chứng

Đề không cho biết tình huống nào làm lộ lỗi; bạn phải tự chạy tay hoặc chạy thử để biết.

**Hướng 1 — Khung sau đơn cuối:** khung chứa đơn cuối list, khung muộn hơn mọi đơn, list một đơn. `lower`, `upper` có thể trả `len(times)` không?

**Hướng 2 — Đơn đúng giờ kết thúc:** khung kết thúc đúng bằng giờ một đơn; hai khung liền nhau phủ cả buổi. Tổng có bằng số đơn không?

**Hướng 3 — Khung ngược, list rỗng:** `start > end`; list giờ rỗng.

**Hướng 4 — So với một cách làm khác:** tự tạo kết quả mong đợi bằng cách đếm thật đơn giản, chạy 1.000 list ngẫu nhiên, đếm số lần hàm của AI cho kết quả khác.

### 4. Yêu cầu

Với vai trò người duyệt mã, bạn phải thực hiện đầy đủ bốn phần sau:

**(1) Tìm dữ liệu làm lộ lỗi**

- Theo các hướng ở mục 3, tự nghĩ ra **ít nhất 6 bộ dữ liệu thử**. Với mỗi bộ: dự đoán kết quả đúng trước, rồi chạy mã của AI và ghi kết quả.
- Ghi vào bảng trong `PHAN_TICH.md`. Các bộ dữ liệu phải làm lộ **cả 3 lỗi** của mã AI.

**(2) Phân tích (viết vào `PHAN_TICH.md`)**

- Với mỗi lỗi: dòng lệnh gây lỗi, nguyên nhân (gắn với câu bất biến, đoạn tìm, hay quy ước khung giờ), và bảng chạy tay `lo`, `hi`, `mid` trên dữ liệu ngắn nhất làm lộ lỗi.
- Đánh giá từng câu trong lời giải thích của AI: câu nào đúng, câu nào sai, vì sao. Vì sao cả ba test đều xanh?
- Điền bảng **"Nhật ký giữ – sửa – loại bỏ"**: phần nào trong mã của AI bạn giữ, phần nào sửa, phần nào bỏ, kèm lý do.
- Đề xuất **giải pháp thứ hai** không tự viết tìm nhị phân (gợi ý: module có sẵn ở Lesson 04). So sánh hai giải pháp theo 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ, thời gian đo với 100.000 đơn và 10.000 khung bằng `timeit`, độ dễ đọc và bảo trì, mức phù hợp với báo cáo bưu cục. Nêu rõ bạn chọn giải pháp nào.

**(3) Sửa mã và cài giải pháp thứ hai (trong `dem_don_ai.py`)**

- Sửa `lower`, `upper`, `count_between` để hết mọi lỗi bạn tìm được; không đổi tên hàm, tham số; vẫn là tìm nhị phân tự viết.
- Viết thêm hàm `count_between_v2(times, start, end)` theo giải pháp thứ hai, cùng kết quả trên mọi đầu vào.

**(4) Kiểm chứng sau khi sửa**

- Chạy lại toàn bộ bộ dữ liệu thử ở phần (1) trên cả hai hàm, ghi vào cột "Sau khi sửa". Mọi dòng phải đúng.
- `pytest -q` vẫn xanh cả 3 test của AI.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex15`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-15 rồi chép các tệp vào kho: `dem_don_ai.py`, `test_dem_don_ai.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã và viết thêm hàm trong `dem_don_ai.py`.
4. Mức AI của bài: AI-2 (được dùng AI để hỏi, giải thích; mọi kết luận phải tự kiểm chứng bằng chạy thật).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
