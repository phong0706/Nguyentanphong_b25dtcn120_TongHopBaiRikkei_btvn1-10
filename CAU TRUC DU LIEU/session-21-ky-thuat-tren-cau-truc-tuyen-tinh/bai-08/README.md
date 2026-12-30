# Lỗi báo cáo doanh thu theo khoảng ngày của chủ khách sạn trên iVIVU

### 1. Bối cảnh nghiệp vụ

![Chọn "ngày 7 đến 7" thì doanh thu ra 0; bảng điều khiển của chuỗi khách sạn quay mãi không xong.](minh_hoa.png)

*Chọn "ngày 7 đến 7" thì doanh thu ra 0; bảng điều khiển của chuỗi khách sạn quay mãi không xong.*

Bạn là kỹ sư phần mềm trong nhóm báo cáo của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Trang quản trị dành cho chủ khách sạn có biểu mẫu "Doanh thu theo khoảng ngày": chủ khách sạn chọn **từ ngày** và **đến ngày** trên lịch, hệ thống trả tổng doanh thu (triệu đồng). Trên lịch, **ngày đếm từ 1** và khoảng được chọn **gồm cả hai đầu**: "ngày 3 đến 5" là ba ngày 3, 4, 5. Trong chương trình, `revenue[k]` là doanh thu của ngày `k + 1`.

Bảng điều khiển gửi một lúc rất nhiều câu hỏi (mỗi ô trên biểu đồ là một khoảng ngày), nên nhóm dùng **mảng cộng dồn** của Lesson 04. Đặc tả:

- `build_prefix(revenue)`: list dài `len(revenue) + 1`, `prefix[0] = 0`, `prefix[k]` là tổng k ngày đầu.
- `period_total(prefix, first_day, last_day)`: tổng doanh thu từ ngày `first_day` đến **hết** ngày `last_day`, với `1 <= first_day <= last_day <= số ngày`. Ngày d nằm ở vị trí `d - 1`, nên đoạn cần cộng là `revenue[first_day - 1 : last_day]`.
- `answer_all(revenue, queries)`: list dòng trả lời, mỗi câu hỏi một dòng. Mảng cộng dồn **dựng một lần** rồi dùng cho mọi câu hỏi: dựng O(n), mỗi câu hỏi O(1).

Kịch bản kiểm tra (đoạn cuối tệp): mười ngày doanh thu `[42, 38, 51, 60, 75, 80, 47, 39, 55, 63]`; năm câu hỏi: cả mười ngày, ngày 3 đến 5, riêng ngày 7, riêng ngày 1, riêng ngày 10.

Kết quả đúng cần hiển thị:

```plaintext
Ngày 1 đến 10: 550 triệu đồng
Ngày 3 đến 5: 186 triệu đồng
Ngày 7 đến 7: 47 triệu đồng
Ngày 1 đến 1: 42 triệu đồng
Ngày 10 đến 10: 63 triệu đồng
```

### 2. Vấn đề hiện tại

Chủ khách sạn và nhóm vận hành phản ánh:

- Chọn "ngày 7 đến 7" thì doanh thu là 0, dù ngày 7 thu 47 triệu. Mọi khoảng một ngày đều ra 0.
- "Ngày 3 đến 5" ra 135 triệu, trong khi cộng tay 51 + 60 + 75 là 186 triệu. Tổng cả mười ngày ra 508 thay vì 550.
- Bảng điều khiển của chuỗi khách sạn có dữ liệu 20.000 ngày (gộp nhiều cơ sở) và gửi 20.000 câu hỏi mỗi lần mở: trang quay mãi rồi bị ngắt. Nhóm đã dùng mảng cộng dồn mà vẫn chậm.

Nhắc lại kiến thức (Lesson 04):

- `prefix[hi] - prefix[lo]` là tổng `a[lo:hi]`: vị trí `lo` **được tính**, vị trí `hi` **không được tính**; số phần tử là `hi - lo`.
- Khi nghiệp vụ dùng ngày đếm từ 1 và gồm cả hai đầu, phải đổi sang vị trí trước khi trừ: viết rõ đoạn `a[lo:hi]` tương ứng rồi mới viết phép trừ.
- Lợi ích của mảng cộng dồn chỉ có khi nó được dựng **một lần**. Dựng lại cho mỗi câu hỏi là O(n) mỗi câu, không hơn gì cộng lại từ đầu.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `doanh_thu_ngay.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def build_prefix(revenue):
    # Mảng cộng dồn dài len(revenue) + 1: prefix[0] = 0, prefix[k] = tổng doanh thu k ngày đầu.
    prefix = [0]
    for amount in revenue:
        prefix.append(prefix[-1] + amount)
    return prefix


def period_total(prefix, first_day, last_day):
    # Tổng doanh thu từ ngày first_day đến hết ngày last_day; ngày đếm từ 1.
    return prefix[last_day] - prefix[first_day]


def answer_all(revenue, queries):
    # List dòng trả lời cho từng (first_day, last_day).
    lines = []
    for first_day, last_day in queries:
        prefix = build_prefix(revenue)
        lines.append(f"Ngày {first_day} đến {last_day}: {period_total(prefix, first_day, last_day)} triệu đồng")
    return lines


if __name__ == "__main__":
    revenue = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63]
    for line in answer_all(revenue, [(1, 10), (3, 5), (7, 7), (1, 1), (10, 10)]):
        print(line)
```

Kết quả hiển thị trên Console:

```plaintext
Ngày 1 đến 10: 508 triệu đồng
Ngày 3 đến 5: 135 triệu đồng
Ngày 7 đến 7: 0 triệu đồng
Ngày 1 đến 1: 0 triệu đồng
Ngày 10 đến 10: 0 triệu đồng
```

Đối chiếu với kết quả đúng: mọi dòng đều thiếu doanh thu của ngày đầu khoảng; ba khoảng một ngày ra 0. Ngoài ra, test dữ liệu lớn trong `test_doanh_thu_ngay.py` không qua vì quá thời gian. `build_prefix` đúng, nên lỗi nằm trong `period_total` và `answer_all`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Viết mảng cộng dồn của mười ngày mẫu. Với "ngày 3 đến 5", mã hiện tại trừ hai phần tử nào, và thực chất cộng những ngày nào?
- Đổi "ngày 3 đến hết ngày 5" sang đoạn `revenue[lo:hi]`: `lo`, `hi` bằng bao nhiêu? Viết công thức tổng quát theo `first_day`, `last_day`.
- Vì sao mọi khoảng một ngày ra 0? Sau khi sửa, `period_total(prefix, 1, 1)` trừ hai phần tử nào?
- Vì sao công thức đúng không bao giờ truy cập ngoài mảng khi `1 <= first_day <= last_day <= n`? Phần tử nào được dùng khi `first_day = 1`?
- Dòng nào làm 20.000 câu hỏi trên 20.000 ngày chạy quá lâu? Mã hiện tại thực hiện khoảng bao nhiêu phép cộng? Sau khi sửa còn bao nhiêu?
- Nếu doanh thu của một ngày được sửa sau khi đã dựng mảng cộng dồn thì điều gì xảy ra với các câu trả lời? (Chỉ nêu nhận xét, không cần cài đặt.)
- Độ phức tạp của `answer_all` theo n ngày và q câu hỏi, trước và sau khi sửa.
- Ghi năm bộ dữ liệu thử: một ngày đầu; một ngày cuối; cả kỳ; hai ngày liền nhau; danh sách câu hỏi rỗng. Kèm kết quả mong đợi (cộng tay) và kết quả chạy thật.

**(2) Sửa lỗi**

- Sửa `period_total` và `answer_all` trong `doanh_thu_ngay.py` đúng đặc tả: kết quả đúng và đủ nhanh. Không đổi tên hàm, tham số, chuỗi trả lời; `period_total` vẫn chỉ là một phép trừ.
- Không sửa `build_prefix` và đoạn chạy thử.
- Chạy `python doanh_thu_ngay.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex08`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-08 rồi chép các tệp vào kho: `doanh_thu_ngay.py`, `test_doanh_thu_ngay.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `doanh_thu_ngay.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
