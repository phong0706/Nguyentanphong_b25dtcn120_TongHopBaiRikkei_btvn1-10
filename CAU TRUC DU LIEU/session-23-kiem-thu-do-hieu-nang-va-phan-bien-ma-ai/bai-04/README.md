# Lỗi công cụ đọc tỉ lệ làm báo cáo hiệu năng KiotViet kết luận sai

### 1. Bối cảnh nghiệp vụ

![Hàm quét tuần tự O(n) bị báo cáo ghi tỉ lệ 2, 4, 8 và kết luận O(n²).](minh_hoa.png)

*Hàm quét tuần tự O(n) bị báo cáo ghi tỉ lệ 2, 4, 8 và kết luận O(n²).*

Bạn là kỹ sư phần mềm trong nhóm hiệu năng của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Trước mỗi bản phát hành, nhóm đo các hàm xử lý danh mục hàng ở bốn kích thước gấp đôi dần (1.000, 2.000, 4.000, 8.000 mã hàng) và ghi lại bảng `(n, mili giây)`. Công cụ `doc_ti_le.py` đọc bảng đó và viết dòng nhận định cho báo cáo độ phức tạp (Lesson 04). Đặc tả:

- `ratios(rows)`: list tỉ lệ thời gian của mỗi dòng so với **dòng ngay trước**. Bảng có ít hơn hai dòng thì trả list rỗng.
- `guess(ratio)`: tỉ lệ nhỏ hơn 1.5 là `O(1) hoặc O(log n)`; từ 1.5 đến dưới 3 là `O(n) hoặc O(n log n)`; từ 3 trở lên là `O(n²)`.
- `verdict(rows)`: trả `tỉ lệ [...] → <độ phức tạp>`, các tỉ lệ làm tròn một chữ số, độ phức tạp lấy theo **tỉ lệ cuối cùng** (kích thước lớn nhất, ít bị nhiễu nhất). Chưa có tỉ lệ nào thì trả `chưa đủ số đo (cần ít nhất 2 kích thước)`.

Kịch bản kiểm tra (đoạn cuối tệp) đọc ba bảng số đo của nhóm: quét tuần tự tìm một mã, so từng cặp tìm mã lặp, tìm nhị phân trên danh mục đã xếp; và một bảng mới đo được một kích thước.

Kết quả đúng cần hiển thị:

```plaintext
quét tuần tự : tỉ lệ [2.0, 2.0, 2.0] → O(n) hoặc O(n log n)
so từng cặp  : tỉ lệ [4.0, 4.1, 4.0] → O(n²)
tìm nhị phân : tỉ lệ [1.0, 1.2, 1.0] → O(1) hoặc O(log n)
mới đo một cỡ: chưa đủ số đo (cần ít nhất 2 kích thước)
```

### 2. Vấn đề hiện tại

Trưởng nhóm phản ánh về báo cáo tuần này:

- Hàm quét tuần tự, vốn là O(n), bị báo cáo ghi tỉ lệ `[2.0, 4.0, 8.2]` và kết luận O(n²); nhóm suýt bỏ công viết lại một hàm không có vấn đề.
- Hàm tìm nhị phân bị ghi là `O(n) hoặc O(n log n)`.
- Bảng mới đo được một kích thước làm công cụ dừng với `IndexError`.

Nhắc lại kiến thức (Lesson 04):

- Tỉ lệ khi n gấp đôi là thời gian của một dòng chia cho **dòng ngay trước**, không phải dòng đầu.
- Tỉ lệ quanh 1: O(1) hoặc O(log n). Quanh 2: O(n) hoặc O(n log n). Quanh 4: O(n²).
- Một kích thước không cho tỉ lệ nào, nên chưa kết luận được gì.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `doc_ti_le.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def ratios(rows):
    # Tỉ lệ thời gian của mỗi dòng so với dòng ngay trước; rows là list (n, mili giây), n gấp đôi dần.
    return [rows[k][1] / rows[0][1] for k in range(1, len(rows))]


def guess(ratio):
    # Độ phức tạp phù hợp với tỉ lệ khi n gấp đôi.
    if ratio < 3:
        return "O(n) hoặc O(n log n)"
    if ratio < 1.5:
        return "O(1) hoặc O(log n)"
    return "O(n²)"


def verdict(rows):
    # Dòng nhận định cho báo cáo: các tỉ lệ làm tròn một chữ số và độ phức tạp theo tỉ lệ cuối.
    values = ratios(rows)
    shown = [round(value, 1) for value in values]
    return f"tỉ lệ {shown} → {guess(values[-1])}"


if __name__ == "__main__":
    scan = [(1000, 0.020), (2000, 0.041), (4000, 0.080), (8000, 0.163)]
    pairs = [(1000, 1.95), (2000, 7.89), (4000, 32.06), (8000, 128.97)]
    bisect_rows = [(1000, 0.0004), (2000, 0.0004), (4000, 0.0005), (8000, 0.0005)]
    print("quét tuần tự :", verdict(scan))
    print("so từng cặp  :", verdict(pairs))
    print("tìm nhị phân :", verdict(bisect_rows))
    print("mới đo một cỡ:", verdict([(1000, 0.5)]))
```

Kết quả hiển thị trên Console:

```plaintext
quét tuần tự : tỉ lệ [2.0, 4.0, 8.2] → O(n²)
so từng cặp  : tỉ lệ [4.0, 16.4, 66.1] → O(n²)
tìm nhị phân : tỉ lệ [1.0, 1.2, 1.2] → O(n) hoặc O(n log n)
Traceback (most recent call last):
  ...
    return f"tỉ lệ {shown} → {guess(values[-1])}"
IndexError: list index out of range
```

Đối chiếu với kết quả đúng: tỉ lệ của bảng quét tuần tự phải quanh 2 ở cả ba dòng; bảng tìm nhị phân phải là `O(1) hoặc O(log n)`; bảng một dòng phải có dòng thông báo thay vì làm dừng chương trình. Các bảng số đo không đổi, nên lỗi nằm trong ba hàm.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Tính tay `ratios` của bảng quét tuần tự theo mã hiện tại và theo đặc tả, ghi phép chia của từng phần tử. Dòng nào chia sai?
- Vì sao với mã hiện tại, một hàm O(n) có tỉ lệ tăng dần 2, 4, 8? Tỉ lệ đó thật ra so thời gian của kích thước nào với kích thước nào?
- Chạy tay `guess(1.0)` trên mã hiện tại: câu lệnh `if` nào được xét trước và trả về gì? Vì sao nhánh `ratio < 1.5` không bao giờ được chạy tới?
- Vì sao bảng một dòng gây `IndexError`? Lỗi phát sinh ở biểu thức nào? Sau khi sửa, `verdict` trả gì?
- Với bảng so từng cặp, sau khi sửa `ratios` thì kết luận có đổi không? Vì sao lỗi của `ratios` không lộ ra ở dòng kết luận của bảng này trên mã hiện tại?
- Vì sao `verdict` lấy tỉ lệ cuối cùng để nhận định? Nêu một bảng số đo mà tỉ lệ đầu và tỉ lệ cuối cho hai kết luận khác nhau.
- Ghi năm bộ thử: bảng rỗng; bảng một dòng; tỉ lệ đúng bằng 1.5; tỉ lệ đúng bằng 3.0; tỉ lệ nhỏ hơn 1. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `ratios`, `guess`, `verdict` trong `doc_ti_le.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi thông báo.
- Không sửa đoạn chạy thử và các bảng số đo.
- Chạy `python doc_ti_le.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 14 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex04`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-04 rồi chép các tệp vào kho: `doc_ti_le.py`, `test_doc_ti_le.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `doc_ti_le.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
