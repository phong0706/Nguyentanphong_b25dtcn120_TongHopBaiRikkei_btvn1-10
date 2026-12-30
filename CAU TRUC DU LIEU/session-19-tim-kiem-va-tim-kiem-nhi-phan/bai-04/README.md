# Lỗi tính cước kiện đúng bằng ngưỡng khối lượng của GHN

### 1. Bối cảnh nghiệp vụ

![Shop gửi kiện đúng 500 g bị tính 27.000 đồng, cao hơn bảng cước công bố.](minh_hoa.png)

*Shop gửi kiện đúng 500 g bị tính 27.000 đồng, cao hơn bảng cước công bố.*

Bạn là kỹ sư phần mềm trong nhóm tính cước của Giao Hàng Nhanh (GHN).

Bảng cước giao nội thành theo khối lượng kiện hàng, công bố trên ứng dụng:

| Khối lượng | Cước |
|---|---|
| đến 500 g | 22.000 đồng |
| trên 500 g đến 1.000 g | 27.000 đồng |
| trên 1.000 g đến 2.000 g | 33.000 đồng |
| trên 2.000 g đến 5.000 g | 45.000 đồng |
| trên 5.000 g | 60.000 đồng |

Chữ **"đến"** gồm cả ngưỡng: kiện đúng 500 g tính 22.000 đồng, kiện 501 g mới tính 27.000 đồng. Nhóm lưu bảng thành hai list `LIMITS` (ngưỡng, tăng dần) và `FEES` (cước, nhiều hơn `LIMITS` một phần tử), rồi tra mức bằng module `bisect` (Lesson 04) thay cho chuỗi `if … elif`. Đặc tả `shipping_fee(weight)`:

- Đầu vào: khối lượng kiện tính bằng gam (số nguyên).
- Đầu ra: cước (số nguyên, đồng). Khối lượng không dương (cân lỗi, nhập sai) trả thông báo đúng từng chữ, ví dụ `Khối lượng không hợp lệ: 0`.
- Giải thuật: B1 khối lượng không dương thì trả thông báo; B2 tìm chỉ số mức bằng hàm `bisect` phù hợp với quy tắc **bằng ngưỡng thuộc mức thấp hơn**; B3 trả `FEES` tại chỉ số đó.

Kịch bản kiểm tra (đoạn cuối tệp): in cước của chín kiện 350, 500, 501, 1.000, 2.000, 5.000, 7.200, 0 và −50 gam.

Kết quả đúng cần hiển thị:

```plaintext
350 g -> 22000
500 g -> 22000
501 g -> 27000
1000 g -> 27000
2000 g -> 33000
5000 g -> 45000
7200 g -> 60000
0 g -> Khối lượng không hợp lệ: 0
-50 g -> Khối lượng không hợp lệ: -50
```

### 2. Vấn đề hiện tại

Bộ phận chăm sóc khách hàng nhận nhiều khiếu nại:

- Shop thời trang gửi áo đóng gói đúng 500 g, ứng dụng báo cước 27.000 đồng, cao hơn bảng công bố 5.000 đồng. Khiếu nại tương tự với kiện đúng 1.000 g, 2.000 g, 5.000 g.
- Kiện 350 g, 501 g, 7.200 g tính đúng, nên đợt kiểm thử trước (chỉ thử khối lượng "lẻ") không lộ lỗi.
- Một máy cân hỏng gửi khối lượng 0 g và −50 g; hệ thống vẫn tính cước 22.000 đồng và in vận đơn.

Nhắc lại kiến thức (Lesson 04):

- `bisect_left(a, x)` chèn **trước** các phần tử bằng `x`, `bisect_right(a, x)` chèn **sau**; hai hàm chỉ khác nhau khi `x` có trong `a`.
- Kết quả của `bisect_*` trên bảng ngưỡng là chỉ số của mức. Chọn hàm theo quy tắc **giá trị bằng ngưỡng thuộc mức nào**.
- Kiểm thử bảng ngưỡng phải thử **đúng các giá trị bằng ngưỡng**, không chỉ giá trị ở giữa mức.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `tinh_cuoc.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
from bisect import bisect_left, bisect_right

LIMITS = [500, 1000, 2000, 5000]          # gam, mỗi mức tính "đến" ngưỡng (gồm cả ngưỡng)
FEES = [22000, 27000, 33000, 45000, 60000]  # đồng; mức cuối cho kiện trên 5.000 g


def shipping_fee(weight):
    # Cước giao nội thành theo khối lượng (gam).
    return FEES[bisect_right(LIMITS, weight)]


if __name__ == "__main__":
    for weight in [350, 500, 501, 1000, 2000, 5000, 7200, 0, -50]:
        print(weight, "g ->", shipping_fee(weight))
```

Kết quả hiển thị trên Console:

```plaintext
350 g -> 22000
500 g -> 27000
501 g -> 27000
1000 g -> 33000
2000 g -> 45000
5000 g -> 60000
7200 g -> 60000
0 g -> 22000
-50 g -> 22000
```

Đối chiếu với kết quả đúng: bốn kiện đúng bằng ngưỡng (500, 1.000, 2.000, 5.000 g) bị tính lên mức trên; hai kiện 0 g và −50 g vẫn được tính cước. Bảng `LIMITS`, `FEES` không đổi, nên lỗi nằm trong `shipping_fee`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Lập bảng cho chín kiện của kịch bản: kết quả `bisect_right(LIMITS, w)`, `bisect_left(LIMITS, w)`, cước mã hiện tại tính và cước đúng.
- Vì sao `bisect_right` làm kiện đúng 500 g lên mức 27.000 đồng? Giải thích bằng định nghĩa "chèn sau các phần tử bằng x".
- Vì sao kiện 350 g, 501 g và 7.200 g không bị ảnh hưởng? Từ đó giải thích vì sao đợt kiểm thử trước không lộ lỗi.
- Bài đọc Lesson 04 dùng `bisect_right` cho bảng xếp loại điểm. Vì sao ở đây phải dùng `bisect_left`? Nêu quy tắc chọn hàm.
- Dòng nào thiếu để chặn khối lượng không dương? Thêm ở đâu và vì sao phải đặt trước lệnh tra bảng?
- Nếu công ty đổi quy tắc thành "từ 500 g trở lên tính 27.000 đồng" thì hàm nào phù hợp? Kiện 500 g khi đó tính bao nhiêu?
- Độ phức tạp thời gian của `shipping_fee` theo k mức cước; so với chuỗi `if … elif` k nhánh.
- Ghi bộ dữ liệu thử gồm mỗi ngưỡng, mỗi ngưỡng cộng 1 gam, 1 gam, 0 gam và một số âm. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `shipping_fee` trong `tinh_cuoc.py` đúng đặc tả. Không đổi tên hàm, tham số, `LIMITS`, `FEES`, thông báo; không dùng chuỗi `if … elif` để chọn mức.
- Không sửa đoạn chạy thử.
- Chạy `python tinh_cuoc.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 4 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex04`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-04 rồi chép các tệp vào kho: `tinh_cuoc.py`, `test_tinh_cuoc.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `tinh_cuoc.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
