# Phân trang kết quả tìm chuyến trên ứng dụng FUTA

### 1. Bối cảnh & Vấn đề

![Khách lật trang kết quả thì thấy một chuyến xuất hiện hai lần, chuyến khác biến mất; trang phải ghép lại đúng một lần mỗi chuyến.](minh_hoa.png)

*Khách lật trang kết quả thì thấy một chuyến xuất hiện hai lần, chuyến khác biến mất; trang phải ghép lại đúng một lần mỗi chuyến.*

Bạn là kỹ sư phần mềm trong nhóm tìm chuyến của ứng dụng FUTA Bus Lines (xe Phương Trang).

Kết quả tìm chuyến của tuyến đông có hàng trăm chuyến, nên ứng dụng hiện theo **trang**: khách chọn tiêu chí sắp xếp, kích thước trang và bấm "Trang sau". Mỗi chuyến là tuple `(mã, giờ khởi hành, giá, số ghế trống)`; list chuyến đến từ máy chủ **theo thứ tự mở bán**. Mỗi lần khách đổi trang, ứng dụng **gọi lại** hàm lấy trang trên toàn bộ list.

Lỗi khách hay gặp ở bản cũ: cùng một chuyến hiện ở **cả trang 1 lẫn trang 2**, còn một chuyến khác thì không trang nào có. Nguyên nhân là bản cũ xếp bằng một thuật toán không ổn định, nên các chuyến bằng nhau đổi chỗ giữa hai lần gọi. Bản mới dùng `sorted` (ổn định, Lesson 04) với `key` tra trong `KEYS` (có sẵn): `giá tăng`, `giờ sớm`, `nhiều ghế trống` (số ghế giảm dần).

### 2. Yêu cầu nghiệp vụ

**2.1. `page_count(total, size)`**: số trang để hiện `total` chuyến, mỗi trang `size` chuyến; 7 chuyến, trang 3 chuyến là 3 trang; 0 chuyến là 0 trang. Không dùng số thực.

**2.2. `get_page(trips, criterion, page, size)`**: trả list dòng của trang `page` (đếm từ 1), mỗi dòng dạng `1. FT101 05:30 250 nghìn, 12 ghế` với số thứ tự **tính trên toàn bảng**. Lỗi thì trả list **một** dòng thông báo. Kiểm tra theo đúng thứ tự: kích thước trang, tiêu chí, list rỗng, số trang:

```plaintext
Kích thước trang phải từ 1 đến 50
Tiêu chí không hợp lệ: rẻ nhất
Không có chuyến
Trang 4 không tồn tại (có 3 trang)
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Chuyến bằng nhau trải qua hai trang.** Ba chuyến cùng 250 nghìn, trang 3 chuyến: ghép mọi trang lại phải được **đúng một lần** mỗi chuyến, theo thứ tự mở bán trong nhóm bằng nhau.

**Bẫy 2 — Trang cuối thiếu.** 7 chuyến, trang 3 chuyến: trang 3 chỉ có 1 dòng, số thứ tự là `7.`.

**Bẫy 3 — Số trang ngoài khoảng.** Trang 0, trang âm, trang lớn hơn số trang: thông báo có số trang thật.

**Bẫy 4 — Thứ tự kiểm tra.** List rỗng mà tiêu chí sai: báo tiêu chí; list rỗng mà kích thước sai: báo kích thước; tiêu chí viết hoa, thừa khoảng trắng vẫn nhận.

**Bẫy 5 — Không sửa dữ liệu, chạy nhanh.** List chuyến giữ thứ tự mở bán sau mọi lời gọi; 10.000 chuyến, đọc liên tiếp 100 trang 50 chuyến xong trong 3 giây.

**Kịch bản chạy thử.** Chạy `python phan_trang.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Trang 1 | 1. FT101 05:30 250 nghìn, 12 ghế | 2. FT103 09:15 250 nghìn, 0 ghế | 3. FT112 22:00 250 nghìn, 8 ghế
Trang 2 | 4. FT110 10:00 275 nghìn, 12 ghế | 5. FT105 13:00 290 nghìn, 5 ghế | 6. FT108 06:30 290 nghìn, 12 ghế
Trang 3 | 7. FT102 07:00 310 nghìn, 20 ghế
1. FT102 07:00 310 nghìn, 20 ghế | 2. FT101 05:30 250 nghìn, 12 ghế | 3. FT108 06:30 290 nghìn, 12 ghế | 4. FT110 10:00 275 nghìn, 12 ghế
['Trang 4 không tồn tại (có 3 trang)'] ['Kích thước trang phải từ 1 đến 50']
['Không có chuyến'] ['Tiêu chí không hợp lệ: rẻ nhất']
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Công thức số trang không dùng số thực; công thức vị trí đầu, vị trí cuối của trang `page`; kiểm tra công thức với 0, 1, 3, 4, 7 chuyến.
- Giải thuật `get_page` từng bước (B1, B2, …) và lưu đồ, đúng thứ tự kiểm tra.
- Giải thích vì sao cách xếp không ổn định có thể làm một chuyến hiện ở hai trang; dựng một ví dụ ba chuyến cùng giá, trang 2 chuyến.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp của một lần gọi `get_page` theo n chuyến và kích thước trang s; khi khách đọc liền p trang, tổng chi phí là bao nhiêu và có cách nào giảm (chỉ nêu ý tưởng)?

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `phan_trang.py`. Không đổi tên, tham số, thông báo; hàm ghi "Có sẵn" và `KEYS` giữ nguyên.
- Dùng `sorted` với `key`; không tự viết thuật toán sắp xếp; không sửa list chuyến.
- Xử lý đủ 5 bẫy ở mục 3; `python phan_trang.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở công thức số trang và vị trí.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex11`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-11 rồi chép các tệp vào kho: `phan_trang.py`, `test_phan_trang.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `phan_trang.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
