# Lỗi làm sạch mã khuyến mãi trước đợt ưu đãi của Xanh SM

### 1. Bối cảnh nghiệp vụ

![Mã khuyến mãi hiện sai thứ tự, trùng lặp và có mã rỗng trên ứng dụng của khách.](minh_hoa.png)

*Mã khuyến mãi hiện sai thứ tự, trùng lặp và có mã rỗng trên ứng dụng của khách.*

Bạn là kỹ sư phần mềm trong nhóm marketing công nghệ của Xanh SM.

Trước mỗi đợt khuyến mãi (Tết, mùa thi, khai trương thành phố mới), các phòng ban gửi **danh sách mã khuyến mãi** bằng bảng tính. Danh sách nhập tay nên bẩn: có mã viết thường, có khoảng trắng thừa, có ô trống, có mã bị nhập hai lần. Trước khi nạp lên hệ thống, mã phải được làm sạch theo đặc tả:

- `clean_codes(codes)`: với từng mã, bỏ khoảng trắng hai đầu và đổi sang **chữ in hoa**; bỏ mã rỗng; bỏ mã trùng (`giam20 ` và `GIAM20` là một mã). Kết quả **giữ thứ tự xuất hiện lần đầu**, vì thứ tự này là thứ tự hiển thị mã trên ứng dụng của khách.
- `new_codes(existing, incoming)`: các mã của đợt mới (đã làm sạch) chưa có trong hệ thống (đã làm sạch), giữ thứ tự của đợt mới. Nhóm dùng hàm này để chỉ nạp mã thật sự mới, tránh ghi đè số lượt dùng của mã cũ.
- Đợt lớn có hàng chục nghìn mã ở mỗi bên và phải xử lý xong trong vài giây.

Ví dụ: đợt `["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]` sau khi làm sạch là `['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']`.

Kịch bản kiểm tra (đoạn cuối tệp): làm sạch đợt ví dụ; tìm mã mới khi hệ thống đã có `GIAM20`, `sanbay`; cuối cùng chạy đợt lớn 60.000 mã cũ và 60.000 mã mới (một nửa trùng).

Kết quả đúng cần hiển thị:

```plaintext
Sau khi làm sạch: ['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']
Mã mới: ['DEMMUA', 'MUAXUAN']
Đợt lớn: 30000 mã mới
```

### 2. Vấn đề hiện tại

Các phòng ban phản ánh:

- Mỗi lần chạy, thứ tự mã trên ứng dụng lại khác; có lần mã chính của đợt (`XANH50`) bị đẩy xuống cuối.
- Mã `GIAM20` và `Giam20` cùng xuất hiện, khách dùng được hai lần một ưu đãi.
- Có một "mã" rỗng hiện trên ứng dụng.
- Nạp đợt lớn mất hàng chục phút.

Nhắc lại kiến thức (Lesson 04 và Lesson 01):

- set **không giữ thứ tự** phần tử. Thứ tự in ra của `list(set(...))` có thể đổi giữa các lần chạy. Loại trùng mà vẫn giữ thứ tự: duyệt list, dùng một set "đã gặp" để kiểm tra, và một list kết quả để giữ thứ tự.
- `x in list` là O(n); `x in set` trung bình O(1). Muốn tra nhiều lần thì đổi list sang set **một lần**, trước vòng lặp.
- Hai chuỗi khác hoa thường là hai khóa khác nhau của set: phải chuẩn hóa trước.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `ma_khuyen_mai.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def clean_codes(codes):
    # Danh sách mã sau khi làm sạch: bỏ khoảng trắng hai đầu, đổi in hoa, bỏ mã rỗng,
    # bỏ mã trùng (không phân biệt hoa thường); giữ thứ tự xuất hiện lần đầu.
    return list(set(code.strip() for code in codes))


def new_codes(existing, incoming):
    # Các mã của incoming (đã làm sạch) chưa có trong existing (đã làm sạch), giữ thứ tự của incoming.
    old = clean_codes(existing)
    return [code for code in clean_codes(incoming) if code not in old]


batch = ["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]
print("Sau khi làm sạch:", clean_codes(batch))
print("Mã mới:", new_codes(["GIAM20", "sanbay"], ["SANBAY", "DEMMUA", "giam20", "DEMMUA", "MUAXUAN"]))
old = ["M%06d" % i for i in range(60000)]
incoming = ["M%06d" % i for i in range(30000, 90000)]
print("Đợt lớn:", len(new_codes(old, incoming)), "mã mới")
```

Kết quả hiển thị trên Console:

```plaintext
Sau khi làm sạch: ['', 'GIAM20', 'XANH50', 'SANBAY', 'Giam20', 'xanhtet']
Mã mới: ['MUAXUAN', 'DEMMUA', 'SANBAY', 'giam20']
(chương trình đứng yên, không in thêm gì; phải bấm Ctrl + C để dừng)
```

Đối chiếu với kết quả đúng: thứ tự mã bị xáo trộn (và đổi sau mỗi lần chạy, vì thứ tự của set phụ thuộc số băm của chuỗi), còn mã rỗng, `GIAM20` và `Giam20` cùng có mặt, và đợt lớn không xong sau vài giây (chương trình vẫn đang chạy, rất chậm). Thứ tự trên máy của bạn có thể khác thứ tự ở trên.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy `python ma_khuyen_mai.py` ba lần với mã hiện tại. Thứ tự mã có giống nhau giữa các lần không? Giải thích bằng kiến thức Lesson 01 về `hash()` của chuỗi.
- Chạy tay `clean_codes` của mã hiện tại trên đợt ví dụ: ghi tập hợp kết quả. Những mã nào còn sai đặc tả và vì sao?
- Thiết kế lại `clean_codes` bằng một set "đã gặp" và một list kết quả. Chạy tay trên đợt ví dụ: ghi set và list sau mỗi mã.
- Trong `new_codes` của mã hiện tại, `code not in old` tốn bao nhiêu bước với `old` có m mã? Cả hàm tốn bao nhiêu với n mã mới (Big-O)? Viết lại để cả hàm là O(n + m) trung bình.
- Đo thời gian `new_codes` trước và sau khi sửa với m = n = 5.000, 10.000, 20.000. Khi kích thước gấp đôi, thời gian tăng khoảng mấy lần?
- Vì sao không thể giữ thứ tự bằng cách sắp xếp kết quả của set theo bảng chữ cái?
- Ghi năm bộ dữ liệu thử: đợt rỗng; đợt chỉ có mã rỗng và khoảng trắng; cùng một mã viết ba kiểu; mã mới trùng với mã cũ khác hoa thường; đợt không có mã mới. Kèm kết quả mong đợi.
- Bộ nhớ phụ của `clean_codes` và `new_codes` sau khi sửa là bao nhiêu?

**(2) Sửa lỗi**

- Sửa `clean_codes` và `new_codes` trong `ma_khuyen_mai.py`. Không đổi tên hàm, tham số.
- Đợt 60.000 mã cũ, 60.000 mã mới phải xong trong 2 giây.
- Chạy `python ma_khuyen_mai.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex06`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-06 rồi chép các tệp vào kho: `ma_khuyen_mai.py`, `test_ma_khuyen_mai.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `ma_khuyen_mai.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
