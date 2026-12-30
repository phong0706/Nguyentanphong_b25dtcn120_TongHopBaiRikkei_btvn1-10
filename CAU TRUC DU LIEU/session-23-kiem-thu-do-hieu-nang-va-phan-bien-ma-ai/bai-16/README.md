# Đọc phiếu nhập kho và bảng test cho các dòng phải báo lỗi trên KiotViet

### 1. Bối cảnh & Vấn đề

![Một dòng sai làm cả phiếu nhập kho bị bỏ mà không ai biết sai ở đâu; mỗi dòng sai phải báo đúng lỗi của nó.](minh_hoa.png)

*Một dòng sai làm cả phiếu nhập kho bị bỏ mà không ai biết sai ở đâu; mỗi dòng sai phải báo đúng lỗi của nó.*

Bạn là kỹ sư phần mềm trong nhóm kho hàng của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Chủ cửa hàng nhập kho bằng cách dán một phiếu từ Excel, mỗi dòng có dạng `mã hàng;số lượng;đơn giá`. Bản hiện tại chỉ cần một dòng sai là bỏ cả phiếu và báo "phiếu lỗi", không nói sai ở đâu. Bạn viết lại phần đọc phiếu: mỗi dòng sai phải **báo đúng lỗi của nó** (Lesson 01: kết quả đúng của một lời gọi có thể là một lỗi), và dựng **bảng test cho các trường hợp phải báo lỗi**.

Nhắc lại kiến thức (Lesson 01):

- Có những lời gọi mà kết quả đúng là **một lỗi**. Test cho chúng dùng `pytest.raises(Loại lỗi, match=...)`: đạt khi khối lệnh báo đúng loại lỗi và lời báo khớp; không báo lỗi thì không đạt.
- Bắt `Exception` là quá rộng: lỗi gõ nhầm tên cũng làm test đạt. Luôn chờ đúng loại lỗi đã hẹn.
- Các trường hợp phải báo lỗi cũng gom được thành bảng bằng `parametrize`, mỗi dòng một kiểu dữ liệu sai.

### 2. Yêu cầu nghiệp vụ

**2.1. `parse_line(line)`**: trả `(mã, số lượng, đơn giá)`. Các cột được bỏ khoảng trắng hai đầu; mã được đổi sang chữ hoa. Dòng sai thì báo `ValueError` với **đúng một** trong năm lời báo của `MESSAGES` (có sẵn), kiểm tra **theo thứ tự**:

1. Tách theo dấu `;` không ra đúng 3 cột: `dòng phải có 3 cột`.
2. Mã không phải `SP` kèm đúng hai chữ số: `mã hàng không hợp lệ`.
3. Số lượng không chỉ gồm chữ số (kể cả rỗng, có dấu trừ, có dấu chấm): `số lượng phải là số nguyên`.
4. Số lượng bằng 0: `số lượng phải lớn hơn 0`.
5. Đơn giá không chỉ gồm chữ số: `đơn giá phải là số nguyên`. Đơn giá 0 hợp lệ (hàng tặng).

**2.2. `read_receipt(lines)`**: trả `(items, errors)`: list các dòng hợp lệ đã đọc, và list `dòng k: <lời báo lỗi>` (k đếm từ 1). Một dòng sai không làm dừng các dòng sau.

**2.3. `check_error_table(cases)`**: mỗi dòng của bảng là `(dòng phiếu, lời báo chờ đợi)`. Trả list số thứ tự (từ 1) các dòng **không đạt**: `parse_line` không báo `ValueError`, hoặc lời báo **không đúng cả câu**.

**2.4. `coverage(cases)`**: từ điển có đủ năm lời báo của `MESSAGES`, giá trị là số dòng của bảng chờ lời báo đó.

**2.5. Bảng `ERROR_CASES`** của bạn: 10 đến 16 dòng, mọi dòng đạt, **mỗi lời báo có ít nhất 2 dòng thuộc hai kiểu sai khác nhau**, không có hai dòng phiếu giống nhau.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Một dòng có nhiều chỗ sai.** `AB1;x;y` sai cả mã, số lượng, đơn giá: chỉ báo lỗi đầu tiên theo thứ tự kiểm tra, tức là lỗi mã.

**Bẫy 2 — Khoảng trắng và chữ thường.** ` sp07 ; 12 ; 0` hợp lệ và cho `("SP07", 12, 0)`.

**Bẫy 3 — Số có dấu.** `-3` và `2.5` không chỉ gồm chữ số: báo lỗi "phải là số nguyên", không phải "lớn hơn 0". `000` là số 0.

**Bẫy 4 — Dòng rỗng và cột rỗng.** Dòng rỗng tách ra một cột: lỗi số cột. `SP01;5;` có ba cột, cột đơn giá rỗng: lỗi đơn giá.

**Bẫy 5 — Bảng test cũng có thể sai.** `check_error_table` phải bắt được dòng chờ nhầm lời báo, và dòng hợp lệ bị đưa nhầm vào bảng lỗi.

**Kịch bản chạy thử.** Chạy `python dong_nhap_kho.py` phải in ra (dòng "Bảng lỗi của bạn" có thể khác số dòng, nhưng danh sách không đạt phải rỗng và mỗi lời báo có ít nhất 2 dòng):

```plaintext
[('SP01', 5, 20), ('SP07', 12, 0)]
dòng 3: số lượng phải lớn hơn 0
dòng 4: mã hàng không hợp lệ
dòng 5: số lượng phải là số nguyên
dòng 6: dòng phải có 3 cột
dòng 7: đơn giá phải là số nguyên
Bảng lỗi của bạn: 12 dòng, không đạt: []
[2, 2, 2, 3, 3]
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của bốn hàm trong trường hợp thường và trong từng bẫy.
- Giải thuật `parse_line` từng bước (B1, B2, …) và lưu đồ năm điểm kiểm tra.
- Bảng thiết kế `ERROR_CASES`: mỗi dòng ghi kiểu sai, lời báo chờ đợi, và vì sao các lời báo đứng trước nó không bị kích hoạt.
- Viết lại ba dòng của bảng dưới dạng test pytest dùng `parametrize` và `pytest.raises(ValueError, match=...)` (ghi vào `PHAN_TICH.md`); giải thích vì sao không dùng `pytest.raises(Exception)`.
- Nêu một bản `parse_line` viết sai thứ tự kiểm tra và dòng trong bảng của bạn bắt được nó.

**(2) Triển khai code**

- Viết thân bốn hàm còn trống và điền bảng `ERROR_CASES` trong `dong_nhap_kho.py`. Không đổi tên, tham số, lời báo; không sửa `MESSAGES`; không dùng `try ... except` để dò kiểu số trong `parse_line`, hãy dùng các phương thức của chuỗi.
- Xử lý đủ 5 bẫy; `pytest -q` xanh cả 32 test có sẵn.
- Mã sạch, tên biến theo snake_case, có chú thích kiểu sai ở từng dòng của `ERROR_CASES`.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex16`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-16 rồi chép các tệp vào kho: `dong_nhap_kho.py`, `test_dong_nhap_kho.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `dong_nhap_kho.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
