# Phản biện mã do AI viết: mục "Được khách khen nhiều nhất" của FUTA

### 1. Bối cảnh & Vấn đề

![Nhóm nhận hàm xếp hạng chuyến do AI viết; ba test đều xanh nhưng chưa ai thử chuyến điểm cao mà giá đắt.](minh_hoa.png)

*Nhóm nhận hàm xếp hạng chuyến do AI viết; ba test đều xanh nhưng chưa ai thử chuyến điểm cao mà giá đắt.*

Bạn là kỹ sư phần mềm trong nhóm ứng dụng đặt vé của FUTA Bus Lines (xe Phương Trang).

Mục **"Được khách khen nhiều nhất"** trên trang tuyến hiện các chuyến theo quy tắc:

- Điểm đánh giá **giảm dần**.
- Cùng điểm: giá **thấp** trước.
- Cùng điểm, cùng giá: giữ **thứ tự mở bán** (thứ tự trong list vào).
- Hàm trả **list mới**; list vào giữ nguyên vì trang quản trị dùng tiếp.

Mỗi chuyến là tuple `(mã chuyến, giờ khởi hành, giá, điểm đánh giá)`. Một bạn trong nhóm nhờ trợ lý AI viết `rank_trips(trips)` theo đúng đặc tả trên, bằng Merge sort (Lesson 02). Đây là bài **phản biện mã do AI sinh** (mức AI-2): mã chạy được, ba test đi kèm đều xanh, nhưng bạn phải tự tìm ra những dữ liệu làm lộ lỗi, sửa, rồi đề xuất một giải pháp thứ hai.

### 2. Mã do AI sinh

Tệp `xep_hang_chuyen.py` trong thư mục khởi đầu:

```python
def comes_first(a, b):
    """True nếu chuyến a phải đứng trước chuyến b."""
    return a[3] > b[3] or a[2] < b[2]


def rank_trips(trips):
    """Trả list mới: điểm đánh giá giảm dần, cùng điểm thì giá thấp trước, cùng nữa giữ thứ tự mở bán."""
    if len(trips) <= 1:
        return trips
    mid = len(trips) // 2
    left = rank_trips(trips[:mid])
    right = rank_trips(trips[mid:])
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    trips = [("FT110", "10:00", 275, 4.6), ("FT108", "06:30", 290, 4.9), ("FT102", "07:00", 310, 4.8)]
    print([t[0] for t in rank_trips(trips)])
```

Lời giải thích AI gửi kèm: "Hàm `comes_first` gói cả hai tiêu chí trong một dòng nên gọn. Merge sort luôn ổn định, nên các chuyến cùng điểm cùng giá tự giữ thứ tự mở bán. Mọi nhánh đều tạo list mới. Ba test đã bao phủ mọi trường hợp."

Ba test trong `test_xep_hang_chuyen.py`: list đã xếp sẵn; ba chuyến lộn xộn mà chuyến điểm cao hơn cũng rẻ hơn; list một chuyến. Kết quả `pytest -q`: `3 passed in 0.01s`. Chạy đoạn cuối tệp:

```plaintext
['FT110', 'FT108', 'FT102']
```

Đoạn cuối tệp in kết quả cho ba chuyến theo thứ tự mở bán FT110 (275 nghìn, 4.6 điểm), FT108 (290 nghìn, 4.9 điểm), FT102 (310 nghìn, 4.8 điểm). Hãy tự tính kết quả đúng trước khi tin dòng in ra.

### 3. Các hướng cần kiểm chứng

Đề không cho biết tình huống nào làm lộ lỗi; bạn phải tự chạy tay hoặc chạy thử để biết.

**Hướng 1 — Điểm cao nhưng đắt hơn:** chuyến 4.9 điểm giá 290 và chuyến 4.6 điểm giá 275. Chuyến nào lên trước?

**Hướng 2 — Cùng điểm, cùng giá:** ba chuyến 4.7 điểm, 250 nghìn, mở bán lần lượt. Thứ tự mở bán còn giữ không? "Merge sort luôn ổn định" có đúng với mọi cách viết không?

**Hướng 3 — List một chuyến:** thêm một phần tử vào kết quả rồi in lại list vào. "Mọi nhánh đều tạo list mới" có đúng không?

**Hướng 4 — So với một cách làm khác:** tự tạo kết quả mong đợi bằng một cách thật đơn giản, chạy 1.000 list ngẫu nhiên, đếm số list mà hàm của AI cho kết quả khác.

### 4. Yêu cầu

Với vai trò người duyệt mã, bạn phải thực hiện đầy đủ bốn phần sau:

**(1) Tìm dữ liệu làm lộ lỗi**

- Theo các hướng ở mục 3, tự nghĩ ra **ít nhất 6 bộ dữ liệu thử**. Với mỗi bộ: dự đoán kết quả đúng trước, rồi chạy mã của AI và ghi kết quả.
- Ghi vào bảng trong `PHAN_TICH.md`. Các bộ dữ liệu phải làm lộ **cả 3 lỗi** của mã AI.

**(2) Phân tích (viết vào `PHAN_TICH.md`)**

- Với mỗi lỗi: dòng lệnh gây lỗi, nguyên nhân (gắn với bước nào của giải thuật Merge sort hay quy tắc nào của đặc tả), và bảng chạy tay trên dữ liệu ngắn nhất làm lộ lỗi.
- Đánh giá từng câu trong lời giải thích của AI: câu nào đúng, câu nào sai, vì sao. Vì sao cả ba test đều xanh?
- Điền bảng **"Nhật ký giữ – sửa – loại bỏ"**: phần nào trong mã của AI bạn giữ, phần nào sửa, phần nào bỏ, kèm lý do.
- Đề xuất **giải pháp thứ hai** không tự viết thuật toán sắp xếp (gợi ý: công cụ có sẵn của Python ở Lesson 04). So sánh hai giải pháp theo 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ, thời gian đo với 20.000 chuyến ngẫu nhiên bằng `timeit`, độ dễ đọc và bảo trì, mức phù hợp với trang tuyến. Nêu rõ bạn chọn giải pháp nào.

**(3) Sửa mã và cài giải pháp thứ hai (trong `xep_hang_chuyen.py`)**

- Sửa `comes_first` và `rank_trips` để hết mọi lỗi bạn tìm được; không đổi tên hàm, tham số; vẫn là Merge sort tự viết.
- Viết thêm hàm `rank_trips_v2(trips)` theo giải pháp thứ hai, cùng kết quả trên mọi đầu vào.

**(4) Kiểm chứng sau khi sửa**

- Chạy lại toàn bộ bộ dữ liệu thử ở phần (1) trên cả hai hàm, ghi vào cột "Sau khi sửa". Mọi dòng phải đúng.
- `pytest -q` vẫn xanh cả 3 test của AI.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex15`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-15 rồi chép các tệp vào kho: `xep_hang_chuyen.py`, `test_xep_hang_chuyen.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã và viết thêm hàm trong `xep_hang_chuyen.py`.
4. Mức AI của bài: AI-2 (được dùng AI để hỏi, giải thích; mọi kết luận phải tự kiểm chứng bằng chạy thật).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
