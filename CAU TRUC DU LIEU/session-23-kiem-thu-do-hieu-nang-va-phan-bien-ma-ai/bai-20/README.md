# Test ngân sách hiệu năng chặn hàm chậm đi theo n trên KiotViet

### 1. Bối cảnh & Vấn đề

![Một lần sửa nhỏ đổi hàm lập báo cáo ca từ O(n) sang O(n²) mà không test nào báo; nhóm thêm test ngân sách tỉ lệ.](minh_hoa.png)

*Một lần sửa nhỏ đổi hàm lập báo cáo ca từ O(n) sang O(n²) mà không test nào báo; nhóm thêm test ngân sách tỉ lệ.*

Bạn là kỹ sư phần mềm trong nhóm hiệu năng của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Tháng trước, một lần sửa nhỏ làm hàm lập báo cáo ca đổi từ O(n) sang O(n²) mà không test nào báo: mọi test chỉ kiểm tra **kết quả**. Hai tuần sau các chuỗi cửa hàng lớn mới phản ánh báo cáo mở chậm. Nhóm quyết định thêm loại test thứ hai, **test ngân sách hiệu năng**: mỗi hàm quan trọng được cấp một **ngân sách tỉ lệ khi n gấp đôi** (Lesson 04), ví dụ 2.5 cho hàm O(n); bản mới làm tỉ lệ vượt ngân sách thì test không đạt, đúng kiểu `assert` của pytest (Lesson 01).

Đồng hồ thật có nhiễu, nên các hàm nhận tham số `clock`; kịch bản và bộ test dùng đồng hồ giả lập `SimClock` cùng ba hàm giả lập `sim_linear`, `sim_quadratic`, `sim_regressed` (có sẵn).

### 2. Yêu cầu nghiệp vụ

**2.1. `measure(func, make_input, sizes, repeat=5, clock=None)`**: như Lesson 04: mỗi kích thước tạo dữ liệu **một lần, ngoài phần bấm giờ**; chạy `repeat` lần, giữ lần nhỏ nhất; trả list `(n, mili giây)`. `clock()` trả giây; không truyền thì dùng `time.perf_counter`.

**2.2. `check_sizes(sizes)`**: báo `ValueError("cần ít nhất 3 kích thước gấp đôi dần")` nếu có ít hơn 3 kích thước hoặc có kích thước không gấp đúng hai lần kích thước trước.

**2.3. `assert_scales(func, make_input, sizes, max_ratio, repeat=5, clock=None)`**: kiểm tra `sizes` **trước khi đo**; đo; với tỉ lệ **đầu tiên** lớn hơn `max_ratio`, báo `AssertionError` với lời báo `tỉ lệ <r> ở n = <n> vượt ngân sách <max_ratio>` (r một chữ số thập phân, n là kích thước của dòng có tỉ lệ đó). Không tỉ lệ nào vượt thì trả bảng số đo.

**2.4. `budget_report(checks, sizes, clock=None)`**: mỗi mục `(tên, hàm, hàm tạo dữ liệu, ngân sách)` cho một dòng `<tên>: đạt (tỉ lệ lớn nhất <r>, ngân sách <b>)` hoặc `<tên>: KHÔNG ĐẠT (<lời báo của assert_scales>)`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Bằng đúng ngân sách.** Tỉ lệ bằng `max_ratio` vẫn đạt; chỉ **lớn hơn** mới không đạt.

**Bẫy 2 — Chậm đi từ một kích thước nào đó.** `sim_regressed` vẫn tuyến tính tới 2.000 phần tử; phải xét **mọi** tỉ lệ, không chỉ tỉ lệ đầu hay cuối.

**Bẫy 3 — Kích thước sai thì không đo.** `[1000, 3000, 9000]` báo `ValueError` ngay, không gọi `make_input` hay `func` lần nào.

**Bẫy 4 — Một mục không đạt không che mục sau.** `budget_report` chạy hết danh sách. Chỉ bắt `AssertionError`; `ValueError` do kích thước sai phải được để nguyên cho người gọi thấy.

**Bẫy 5 — Nhiễu.** Mỗi lần chạy của hàm giả lập bị cộng thêm một khoản khác nhau, có lần bằng 0; giữ lần nhỏ nhất thì tỉ lệ ra đúng 2.0 và 4.0.

**Kịch bản chạy thử.** Chạy `python ngan_sach_hieu_nang.py` phải in ra đúng:

```plaintext
tìm mã hàng: đạt (tỉ lệ lớn nhất 2.0, ngân sách 2.5)
lọc mã lặp: KHÔNG ĐẠT (tỉ lệ 4.0 ở n = 2000 vượt ngân sách 2.5)
lọc mã lặp, ngân sách O(n²): đạt (tỉ lệ lớn nhất 4.0, ngân sách 4.5)
báo cáo ca: KHÔNG ĐẠT (tỉ lệ 3.0 ở n = 4000 vượt ngân sách 2.5)
ValueError: cần ít nhất 3 kích thước gấp đôi dần
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của bốn hàm trong trường hợp thường và trong từng bẫy.
- Tính tay bảng số đo và các tỉ lệ của `sim_regressed` ở bốn kích thước của kịch bản; chỉ ra tỉ lệ nào vượt ngân sách 2.5.
- Giải thuật `assert_scales` từng bước và lưu đồ, có đủ ba lối ra (`ValueError`, `AssertionError`, trả bảng).
- Viết một test pytest dùng `assert_scales` cho hàm `sorted` với ngân sách bạn chọn, và một test dùng `pytest.raises(ValueError, match=...)` cho kích thước sai (ghi vào `PHAN_TICH.md`).

**(2) Triển khai code**

- Viết thân bốn hàm còn trống trong `ngan_sach_hieu_nang.py`. Không đổi tên, tham số, lời báo; không sửa các phần ghi "Có sẵn".
- Xử lý đủ 5 bẫy; `python ngan_sach_hieu_nang.py` in đúng kịch bản; `pytest -q` xanh cả 14 test có sẵn.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: dùng `measure` với **đồng hồ thật** cho một hàm O(n) tự viết (ví dụ cộng dồn một list) ở bốn kích thước gấp đôi dần. Lặp phép đo 30 lần cho mỗi `repeat` = 1, 3, 7 và ghi tỉ lệ lớn nhất của từng lần. Ghi phiên bản Python và máy đo.
- Lập bảng: với mỗi `repeat`, tỉ lệ lớn nhất nhỏ nhất, ở giữa, lớn nhất; bao nhiêu lần trong 30 lần vượt 2.5 và vượt 3.0.
- Một test hiệu năng "lúc đạt lúc không" gây hại gì cho nhóm? Dựa trên số đo của bạn, đề xuất ngân sách và `repeat` cho hàm O(n), và nêu ngân sách đó còn bắt được lỗi O(n) thành O(n²) không. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex20`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-20 rồi chép các tệp vào kho: `ngan_sach_hieu_nang.py`, `test_ngan_sach_hieu_nang.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `ngan_sach_hieu_nang.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
