# Lỗi gom chuyến theo quận trên bảng điều phối Xanh SM

### 1. Bối cảnh nghiệp vụ

![Trưởng ca thấy mọi quận cùng một danh sách chuyến và điều xe dự phòng tới quận không có khách.](minh_hoa.png)

*Trưởng ca thấy mọi quận cùng một danh sách chuyến và điều xe dự phòng tới quận không có khách.*

Bạn là kỹ sư phần mềm trong nhóm điều phối khung giờ cao điểm của Xanh SM.

Trước giờ cao điểm, bảng điều phối hiển thị các **chuyến đang chờ xe theo quận** để trưởng ca điều thêm xe tới quận đông. Đầu vào là list các cặp `(mã chuyến, quận đón khách)` theo thứ tự khách đặt, và list các quận mà trưởng ca đang theo dõi.

Đặc tả:

- `group_by_district(trips, districts)`: trả dict. Mỗi quận trong `districts` là một khóa (đúng thứ tự của `districts`, **kể cả quận chưa có chuyến**, để bảng luôn hiện đủ các cột); giá trị là list mã chuyến của quận đó theo thứ tự đặt. Chuyến ở quận ngoài danh sách được gom vào khóa `"Khác"`, đặt sau cùng; khóa này chỉ có khi có ít nhất một chuyến như vậy.
- `busiest(groups)`: quận có **nhiều chuyến nhất**; nếu bằng nhau thì lấy quận đứng trước; `groups` rỗng thì trả `None`. Trưởng ca điều xe dự phòng tới quận này.
- Mỗi quận phải có **list riêng** của mình: thêm chuyến vào một quận không được làm đổi quận khác.

Ví dụ: với bảy chuyến của kịch bản và danh sách theo dõi `Ba Đình`, `Cầu Giấy`, `Hai Bà Trưng`, quận `Ba Đình` có `CX101`, `CX103`, `CX106`; quận `Hai Bà Trưng` có list rỗng; `Long Biên`, `Gia Lâm` không được theo dõi nên hai chuyến đó vào `"Khác"`.

Kịch bản kiểm tra (đoạn cuối tệp): gom bảy chuyến, in từng quận và list chuyến, rồi in quận đông nhất.

Kết quả đúng cần hiển thị:

```plaintext
Ba Đình -> ['CX101', 'CX103', 'CX106']
Cầu Giấy -> ['CX102', 'CX105']
Hai Bà Trưng -> []
Khác -> ['CX104', 'CX107']
Đông nhất: Ba Đình
```

### 2. Vấn đề hiện tại

Trưởng ca phản ánh:

- Mọi quận trên bảng đều hiện **cùng một danh sách** gồm tất cả chuyến của các quận được theo dõi, kể cả quận chưa có ai đặt xe.
- Cột "Khác" chỉ hiện một chuyến, dù có nhiều khách đặt xe ở quận ngoài danh sách.
- Hệ thống báo quận đông nhất là `Hai Bà Trưng`, nơi không có chuyến nào; xe dự phòng bị điều tới đó.

Nhắc lại kiến thức (Lesson 04):

- Gom nhóm: dict mà mỗi giá trị là **một list riêng**. `dict.fromkeys(keys, [])` dùng **cùng một** list cho mọi khóa: thêm vào list của một khóa là thêm cho tất cả.
- `groups.setdefault(key, [])` trả list sẵn có của khóa, lần đầu thì tạo list rỗng mới rồi trả list đó; sau đó `append` vào list.
- `max(groups, key=len)` duyệt các **khóa** và so `len(khóa)`, tức là độ dài tên quận, không phải số chuyến.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `gom_chuyen.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def group_by_district(trips, districts):
    # trips: list các cặp (mã chuyến, quận đón khách); districts: list quận cần hiển thị.
    # Trả dict: mỗi quận trong districts (đúng thứ tự, kể cả quận chưa có chuyến) -> list mã chuyến
    # theo thứ tự trong trips; chuyến ở quận ngoài districts gom vào khóa "Khác" (chỉ có khi có ít nhất một chuyến).
    groups = dict.fromkeys(districts, [])
    for code, district in trips:
        if district in groups:
            groups[district].append(code)
        else:
            groups["Khác"] = [code]
    return groups


def busiest(groups):
    # Quận có nhiều chuyến nhất; bằng nhau thì lấy quận đứng trước. groups rỗng thì trả None.
    if not groups:
        return None
    return max(groups, key=len)


trips = [("CX101", "Ba Đình"), ("CX102", "Cầu Giấy"), ("CX103", "Ba Đình"), ("CX104", "Long Biên"),
         ("CX105", "Cầu Giấy"), ("CX106", "Ba Đình"), ("CX107", "Gia Lâm")]
groups = group_by_district(trips, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])
for district in groups:
    print(district, "->", groups[district])
print("Đông nhất:", busiest(groups))
```

Kết quả hiển thị trên Console:

```plaintext
Ba Đình -> ['CX101', 'CX102', 'CX103', 'CX105', 'CX106']
Cầu Giấy -> ['CX101', 'CX102', 'CX103', 'CX105', 'CX106']
Hai Bà Trưng -> ['CX101', 'CX102', 'CX103', 'CX105', 'CX106']
Khác -> ['CX107']
Đông nhất: Hai Bà Trưng
```

Đối chiếu với kết quả đúng: ba quận cùng hiện một list năm chuyến, `"Khác"` chỉ còn `CX107`, và quận "đông nhất" là quận có tên dài nhất.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `group_by_district` của mã hiện tại trên bảy chuyến: ghi `groups` sau mỗi chuyến. Có bao nhiêu đối tượng list khác nhau trong `groups`? Dùng `id(...)` để kiểm chứng.
- Vì sao `dict.fromkeys(districts, [])` làm mọi quận dùng chung một list? Viết lại phần khởi tạo để mỗi quận có list riêng.
- Dòng nào làm `"Khác"` chỉ còn chuyến cuối? Sửa bằng `setdefault` hoặc bằng `if` kiểm tra khóa. Hai cách có cùng độ phức tạp không?
- `max(groups, key=len)` so sánh cái gì? Với kịch bản, vì sao kết quả là `Hai Bà Trưng`? Viết lại `busiest` bằng một vòng lặp, đúng quy tắc "bằng nhau thì lấy quận đứng trước".
- Nếu đổi điều kiện trong `busiest` từ `>` sang `>=`, quận nào được chọn khi hai quận bằng số chuyến? Vì sao đặc tả cần quy tắc rõ ràng cho trường hợp bằng nhau?
- Với n chuyến và k quận theo dõi, `group_by_district` sau khi sửa tốn bao nhiêu (Big-O)? Kiểm tra `district in groups` tốn bao nhiêu và vì sao không kiểm tra `district in districts`?
- Ghi năm bộ dữ liệu thử: không có chuyến; mọi chuyến đều ở quận ngoài danh sách; danh sách quận rỗng; hai quận bằng số chuyến; quận có tên dài nhất nhưng ít chuyến nhất. Kèm kết quả mong đợi.
- Thứ tự khóa của dict trả về sau khi sửa là gì? Vì sao `"Khác"` luôn đứng cuối mà không cần sắp xếp?

**(2) Sửa lỗi**

- Sửa `group_by_district` và `busiest` trong `gom_chuyen.py`. Không đổi tên hàm, tham số, tên khóa `"Khác"`.
- Chạy `python gom_chuyen.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex07`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-07 rồi chép các tệp vào kho: `gom_chuyen.py`, `test_gom_chuyen.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `gom_chuyen.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
