# Lỗi biểu đồ trung bình trượt lượt tìm kiếm khách sạn trên iVIVU

### 1. Bối cảnh nghiệp vụ

![Đường trung bình 3 giờ chỉ tăng, cao hơn cả giờ đông nhất; chọn k lớn hơn số giờ vẫn vẽ ra một điểm.](minh_hoa.png)

*Đường trung bình 3 giờ chỉ tăng, cao hơn cả giờ đông nhất; chọn k lớn hơn số giờ vẫn vẽ ra một điểm.*

Bạn là kỹ sư phần mềm trong nhóm phân tích dữ liệu của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Nhóm tiếp thị theo dõi **số lượt tìm kiếm khách sạn Đà Lạt theo từng giờ** để quyết định giờ chạy quảng cáo. Số liệu từng giờ dao động mạnh, nên biểu đồ hiển thị **trung bình trượt k giờ**: mỗi điểm là trung bình của k giờ liên tiếp. `counts[h]` là số lượt tìm kiếm của giờ thứ h.

Nhóm viết theo kỹ thuật **cửa sổ trượt kích thước cố định** của Lesson 04, đặc tả:

- `window_sums(counts, k)`: trả list tổng của mọi cửa sổ k giờ liên tiếp, theo thứ tự từ trái sang; có `len(counts) - k + 1` cửa sổ.
- Giải thuật: B1 `k <= 0` thì báo `ValueError("k phải lớn hơn 0")`; `k` lớn hơn số giờ thì trả `[]`; B2 tính tổng k giờ đầu, ghi vào kết quả; B3 còn giờ kế tiếp thì **cộng giờ mới và trừ giờ vừa ra khỏi cửa sổ**; B4 ghi tổng mới, quay lại B3.
- `moving_average(counts, k)`: mỗi tổng chia cho k.
- `average_line(counts, k)`: dòng số liệu cho biểu đồ; không có cửa sổ nào thì in `(không đủ dữ liệu)`.

Kịch bản kiểm tra (đoạn cuối tệp): tám giờ `[40, 55, 70, 120, 90, 60, 30, 85]`; k = 3; k = 1 (chính dãy gốc); k = 8 (một cửa sổ là cả dãy); k = 9 (nhiều hơn số giờ); k = 0 (nhập sai).

Kết quả đúng cần hiển thị:

```plaintext
TB 3 giờ: 55.0 81.7 93.3 90.0 60.0 58.3
TB 1 giờ: 40.0 55.0 70.0 120.0 90.0 60.0 30.0 85.0
TB 8 giờ: 68.8
TB 9 giờ: (không đủ dữ liệu)
Lỗi: k phải lớn hơn 0
```

### 2. Vấn đề hiện tại

Nhóm tiếp thị và nhóm vận hành phản ánh:

- Đường trung bình 3 giờ **chỉ tăng, không bao giờ giảm**: 55,0 rồi 95,0, 125,0... đến 183,3, cao hơn cả giờ đông nhất (120 lượt). Nhóm tiếp thị đã dồn ngân sách quảng cáo vào cuối ngày theo biểu đồ này.
- Chọn k = 9 trên dữ liệu 8 giờ, biểu đồ vẫn vẽ một điểm 61,1 thay vì báo không đủ dữ liệu.
- Nhập nhầm k = 0 thì trang báo lỗi `ZeroDivisionError` khó hiểu thay vì thông báo "k phải lớn hơn 0".
- Với k = 8, kết quả vẫn đúng (68,8), nên đợt kiểm thử chỉ thử "một cửa sổ là cả dãy" đã không thấy lỗi.

Nhắc lại kiến thức (Lesson 04):

- Khi cửa sổ trượt sang phải một vị trí, nó nhận thêm `counts[i]` và mất `counts[i - k]`; tổng mới là `total + counts[i] - counts[i - k]`.
- Số cửa sổ là n - k + 1: `k = n` cho đúng một cửa sổ, `k > n` không có cửa sổ nào (trả `[]`), `k <= 0` là đầu vào sai (báo `ValueError`).
- Luôn đối chiếu với cách tính lại từ đầu `sum(counts[i:i + k])` trên dữ liệu nhỏ.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `luot_tim_kiem.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def window_sums(counts, k):
    # Tổng của mọi cửa sổ k giờ liên tiếp.
    total = sum(counts[:k])
    result = [total]
    for i in range(k, len(counts)):
        total += counts[i]
        result.append(total)
    return result


def moving_average(counts, k):
    # Trung bình trượt: mỗi tổng cửa sổ chia cho k.
    return [total / k for total in window_sums(counts, k)]


def average_line(counts, k):
    # Dòng số liệu cho biểu đồ, mỗi giá trị một chữ số thập phân.
    averages = moving_average(counts, k)
    if not averages:
        return f"TB {k} giờ: (không đủ dữ liệu)"
    return f"TB {k} giờ: " + " ".join(f"{value:.1f}" for value in averages)


if __name__ == "__main__":
    counts = [40, 55, 70, 120, 90, 60, 30, 85]
    for k in [3, 1, 8, 9]:
        print(average_line(counts, k))
    try:
        print(average_line(counts, 0))
    except ValueError as error:
        print("Lỗi:", error)
```

Kết quả hiển thị trên Console:

```plaintext
TB 3 giờ: 55.0 95.0 125.0 145.0 155.0 183.3
TB 1 giờ: 40.0 95.0 165.0 285.0 375.0 435.0 465.0 550.0
TB 8 giờ: 68.8
TB 9 giờ: 61.1
Traceback (most recent call last):
  ...
    return [total / k for total in window_sums(counts, k)]
ZeroDivisionError: division by zero
```

Đối chiếu với kết quả đúng: dòng k = 3 chỉ đúng giá trị đầu; dòng k = 1 thành tổng cộng dồn; dòng k = 8 đúng; dòng k = 9 in một số thay vì báo không đủ dữ liệu; k = 0 làm chương trình dừng với lỗi chia cho 0. Số liệu từng giờ không đổi, nên lỗi nằm trong `window_sums`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại với k = 3: ghi từng vòng gồm `i`, `counts[i]`, `total` sau vòng đó; so với tổng đúng của từng cửa sổ.
- Dòng nào làm tổng chỉ tăng? Lỗi trái với bước nào của giải thuật? Giờ nào đáng lẽ phải được trừ ở vòng `i = 3`?
- Vì sao k = 8 vẫn cho kết quả đúng dù hàm có lỗi? Điều này nói gì về việc chọn dữ liệu thử?
- Với k = 9, mã hiện tại trả về gì và vì sao? Theo đặc tả phải trả về gì? Vì sao `[]` hợp lý hơn báo lỗi?
- Với k = 0, lỗi `ZeroDivisionError` phát sinh ở hàm nào? Vì sao nên báo `ValueError` ngay trong `window_sums`?
- Sau khi sửa, chạy tay lại k = 3 và ghi sáu tổng; trung bình cao nhất là bao nhiêu, ở ba giờ nào?
- Với 200.000 giờ và k = 50.000: cách tính lại từ đầu cần khoảng bao nhiêu phép cộng? Cửa sổ trượt cần bao nhiêu? Độ phức tạp của mỗi cách.
- Ghi năm bộ dữ liệu thử: k = 1; k = n; k = n + 1; dãy rỗng; k = 0. Kèm kết quả mong đợi và kết quả chạy thật.

**(2) Sửa lỗi**

- Sửa `window_sums` trong `luot_tim_kiem.py` đúng đặc tả, kể cả hai trường hợp biên của k. Không đổi tên hàm, tham số, chuỗi thông báo; không tính lại `sum()` của cả cửa sổ trong vòng lặp.
- Không sửa `moving_average`, `average_line` và đoạn chạy thử.
- Chạy `python luot_tim_kiem.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 6 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex06`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-06 rồi chép các tệp vào kho: `luot_tim_kiem.py`, `test_luot_tim_kiem.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `luot_tim_kiem.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
