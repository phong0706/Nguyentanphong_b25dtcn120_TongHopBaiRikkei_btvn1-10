# Phiếu phản biện tự động cho hàm do AI viết trên KiotViet

### 1. Bối cảnh & Vấn đề

![Bốn bản mã do AI viết cho cùng một yêu cầu; phiếu phản biện cho biết bản nào giữ, sửa hay loại bỏ.](minh_hoa.png)

*Bốn bản mã do AI viết cho cùng một yêu cầu; phiếu phản biện cho biết bản nào giữ, sửa hay loại bỏ.*

Bạn là kỹ sư phần mềm trong nhóm báo cáo của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Bảng "Hàng bán chạy" cần hàm trả `k` số lượng bán cao nhất, từ cao xuống thấp. Bốn kỹ sư cùng nhờ trợ lý AI viết và nộp bốn bản `ai_best_a` đến `ai_best_d` (có sẵn trong tệp). Thay vì phản biện bằng tay từng bản, trưởng nhóm muốn một **phiếu phản biện tự động** chạy các bước của quy trình năm bước (Lesson 03): bước 2 là bảng test biên, bước 3 là đối chiếu với bản đối chứng `best_brute`, kèm kiểm tra tác dụng phụ, rồi đề xuất quyết định cho nhật ký giữ – sửa – loại bỏ.

Yêu cầu của hàm cần phản biện: nhận list số lượng bán `sales` (chưa xếp) và `k`; trả `k` số lớn nhất, từ cao xuống thấp; `k` lớn hơn số mặt hàng thì trả tất cả; `k = 0` trả list rỗng; **không sửa** `sales`.

Nhắc lại kiến thức (Lesson 03):

- Quy trình năm bước phản biện mã do AI sinh: B1 đọc hiểu; B2 chạy test biên theo năm nhóm; B3 đối chiếu với lời giải vét cạn trên dữ liệu ngẫu nhiên nhỏ; B4 kiểm tra độ phức tạp và chi phí ẩn; B5 ghi nhật ký giữ – sửa – loại bỏ.
- Mỗi bước bắt một loại lỗi khác nhau. Đối chiếu chỉ so **kết quả trả về**; **tác dụng phụ** (hàm sửa danh sách của người gọi) phải được kiểm tra riêng bằng cách so dữ liệu trước và sau lời gọi.
- Khi hàm đang phản biện có thể sửa dữ liệu, mỗi lời gọi phải nhận một **bản sao** `list(...)`; nếu không, lần gọi sau chạy trên dữ liệu đã hỏng.
- Mỗi quyết định trong nhật ký phải chỉ được vào một bằng chứng: một dòng test không đạt, một số bộ đối chiếu sai, hoặc một số đo.

### 2. Yêu cầu nghiệp vụ

**2.1. `table_step(func, table)`**: list số thứ tự (từ 1) các dòng `((sales, k), expected)` không đạt. Hàm báo lỗi cũng là không đạt.

**2.2. `compare_step(func, brute, cases)`**: số bộ `(sales, k)` làm `func` cho kết quả khác `brute`. `func` báo lỗi cũng tính là khác.

**2.3. `side_effect_step(func, table)`**: list số thứ tự các dòng mà danh sách truyền cho hàm **bị đổi** sau lời gọi. Hàm báo lỗi vẫn được xét.

**2.4. `decide(failed_rows, wrong, total, changed_rows)`**: `giữ` nếu cả ba kết quả đều sạch; `loại bỏ` nếu sai **hơn nửa** số bộ đối chiếu; còn lại là `sửa`.

**2.5. `review(name, func, brute, table, cases)`**: năm dòng của phiếu, đúng mẫu ở kịch bản chạy thử.

Bảng `TABLE` sáu dòng và hàm `make_cases` có sẵn.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Công cụ không được làm hỏng dữ liệu thử.** Bản A xếp lại danh sách tại chỗ. Ở mọi bước, hàm đang phản biện chỉ được nhận **bản sao**; `TABLE` và `cases` phải còn nguyên sau khi chạy phiếu.

**Bẫy 2 — Hàm báo lỗi.** Bản B dừng vì `ValueError` khi `k` lớn hơn số mặt hàng. Phiếu ghi dòng đó là không đạt và chạy tiếp.

**Bẫy 3 — Kết quả đúng, vẫn phải sửa.** Bản A qua hết bảng test và đối chiếu; chỉ bước tác dụng phụ bắt được. Quyết định là `sửa`, không phải `giữ`.

**Bẫy 4 — Biên của "hơn nửa".** Sai 100 trên 200 bộ là `sửa`; sai 101 là `loại bỏ`. Bảng rỗng, 0 bộ đối chiếu: `giữ`.

**Bẫy 5 — Tác dụng phụ trước khi báo lỗi.** Một hàm xóa phần tử rồi mới báo lỗi vẫn phải được ghi là sửa dữ liệu.

**Kịch bản chạy thử.** Chạy `python phieu_phan_bien.py` phải in ra đúng:

```plaintext
ai_best_a
  B2 test biên: 6/6 dòng đạt
  B3 đối chiếu: sai 0/200 bộ
  tác dụng phụ: sửa dữ liệu ở dòng 4, 5, 6
  quyết định: sửa
ai_best_b
  B2 test biên: 5/6 dòng đạt, không đạt: dòng 5
  B3 đối chiếu: sai 54/200 bộ
  tác dụng phụ: không
  quyết định: sửa
ai_best_c
  B2 test biên: 3/6 dòng đạt, không đạt: dòng 4, 5, 6
  B3 đối chiếu: sai 128/200 bộ
  tác dụng phụ: không
  quyết định: loại bỏ
ai_best_d
  B2 test biên: 6/6 dòng đạt
  B3 đối chiếu: sai 0/200 bộ
  tác dụng phụ: không
  quyết định: giữ
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của năm hàm trong trường hợp thường và trong từng bẫy.
- Bước 1 (đọc hiểu) cho cả bốn bản AI: nói lại từng dòng làm gì; dự đoán trước mỗi bản sẽ vấp ở bước nào, rồi đối chiếu với phiếu.
- Với bản C: giải thích vì sao dòng 3 của bảng `([5, 5, 5], 2)` vẫn đạt, và `sorted(sales)[-0:]` trả về gì.
- Giải thuật `side_effect_step` từng bước (B1, B2, …) và lưu đồ.
- Nhật ký giữ – sửa – loại bỏ cho bốn bản: phần mã, quyết định, bằng chứng lấy từ phiếu; với bản phải sửa, ghi dòng sửa đề xuất.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `phieu_phan_bien.py`; được thêm hàm phụ. Không đổi tên, tham số, chuỗi thông báo; không sửa các hàm ghi "Có sẵn" và `TABLE`; không dùng module `copy`.
- Xử lý đủ 5 bẫy; `python phieu_phan_bien.py` in đúng kịch bản; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, tên biến theo snake_case, có chú thích ở chỗ tạo bản sao.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex12`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-12 rồi chép các tệp vào kho: `phieu_phan_bien.py`, `test_phieu_phan_bien.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `phieu_phan_bien.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
