# Phản biện hàm chia nhóm học tập do AI viết cho Vinschool

### 1. Bối cảnh & Vấn đề

![Hai học sinh cuối sổ điểm của Vinschool không được xếp vào nhóm nào](minh_hoa.png)

*Hai học sinh cuối sổ điểm của Vinschool không được xếp vào nhóm nào*

Giáo viên **Vinschool** chia lớp thành các **nhóm học tập** theo thứ tự sổ điểm. Trợ lý AI viết `ai_groups` kèm lời nhắn "đã chạy thử, đúng". Tuần đầu, lớp 8 học sinh chia nhóm 3 thì hai em cuối sổ không có nhóm, danh sách lớp bị xóa sau khi chia.

Yêu cầu của hàm: trả list các nhóm `size` người theo thứ tự danh sách, **nhóm cuối giữ số học sinh còn dư**; `size <= 0` báo `ValueError`; **không sửa** danh sách. Việc của bạn: đối chiếu với bản đối chứng `groups_brute` theo hạt giống, **thu nhỏ** bộ lỗi, viết bản sửa `groups`, rồi đo.

Bạn xây dựng **"Vinschool Grouping Review CLI"**.

### 2. Yêu cầu nghiệp vụ

`ai_groups`, `groups_brute` có sẵn, **không sửa**. `check_case` chạy hàm trên **bản sao** của bộ `(students, size)`, trả hai kết luận: sai kết quả, sửa dữ liệu; bộ lỗi có ít nhất một trong hai.

Quy tắc của `shrink`: (a) thử bỏ từng học sinh từ trái sang phải, bỏ được thì quay lại vị trí đầu; (b) khi không bỏ được ai và `size > 1`, thử giảm `size` đi 1: được thì quay lại (a), không thì dừng.

- **Chức năng 1 — Xem danh sách lớp**, cuối cùng `Có <n> học sinh`.

- **Chức năng 2 — Chia nhóm bằng hai bản** (1 đến 50 người mỗi nhóm): in `Bản AI: <a> nhóm, nhóm cuối <list>` và dòng tương tự cho `Bản của bạn`.

- **Chức năng 3, 4 — Đối chiếu** bản AI hoặc bản của bạn (nhập hạt giống, số bộ): in `Hạt giống <s>: <tên> khớp cả <r> bộ, không sửa dữ liệu`, hoặc hai dòng `Hạt giống <s>: <tên> sai kết quả <a>/<r> bộ, sửa dữ liệu <b>/<r> bộ` và `Bộ lỗi đầu tiên: học sinh <list>, nhóm <k> người`.

- **Chức năng 5 — Thu nhỏ bộ lỗi đầu tiên của bản AI**: in thêm `Thu nhỏ còn: học sinh <list>, nhóm <k> người sau <t> lần thử`.

- **Chức năng 6 — Đo** (`benchmark` có sẵn). **Chức năng 7 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `) do `parse_number` và `shrink` tạo ra, ví dụ `Số bộ phải là số nguyên từ 1 đến 5000`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== VINSCHOOL - PHẢN BIỆN HÀM CHIA NHÓM DO AI VIẾT =====
1. Xem danh sách lớp
2. Chia nhóm bằng hai bản
3. Đối chiếu bản AI với bản đối chứng
4. Đối chiếu bản của bạn với bản đối chứng
5. Thu nhỏ bộ lỗi đầu tiên của bản AI
6. Đo bản AI và bản của bạn
7. Thoát
Chọn chức năng (1-7): 1
Lớp: An, Bình, Chi, Dũng, Giang, Hà, Khoa, Linh
Có 8 học sinh

[menu chính]
Chọn chức năng (1-7): 2
Số người mỗi nhóm: 3
Bản AI: 2 nhóm, nhóm cuối ['Dũng', 'Giang', 'Hà']
Bản của bạn: 3 nhóm, nhóm cuối ['Khoa', 'Linh']

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 6 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | bản AI (ms) | bản của bạn (ms)
n=10000 | 7.2 | 0.23
n=20000 | 34.1 | 0.47
n=40000 | 143.8 | 0.98
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhóm cuối còn dư.** 8 học sinh, nhóm 3 người: nhóm cuối 2 người; lớp rỗng trả `[]`.

**Bẫy 2 — `size <= 0`.** Báo `ValueError("Số người mỗi nhóm phải lớn hơn 0")`.

**Bẫy 3 — Đúng kết quả nhưng sửa dữ liệu.** 4 học sinh, nhóm 2: vẫn là bộ lỗi.

**Bẫy 4 — Thu nhỏ hai chiều.** Giảm được `size` thì bỏ học sinh lại từ đầu.

**Bẫy 5 — Dữ liệu lớn.** 400.000 học sinh trong 2 giây, không dùng `pop(0)`.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Nhật ký phản biện `ai_groups` theo mẫu trong `PHAN_TICH.md`, kèm **chi phí ẩn** trong vòng lặp.
- Bảng chạy tay `shrink` trên bộ lỗi đầu tiên của hạt giống 8; bộ nhỏ nhất còn chỉ vào lỗi của bộ gốc không.
- Thiết kế `groups`, Big-O; số đo chức năng 6 trên máy bạn; yêu cầu đủ năm phần lẽ ra phải gửi cho AI.
- **Nghiên cứu mở rộng (AI-1):** tìm hiểu thu nhỏ bằng **chia đôi** (delta debugging); tạo `nghien_cuu.py` (nộp cùng bài) viết `shrink_halves` thử bỏ cả nửa trước khi bỏ từng học sinh, so số lần thử với `shrink` ở ba cỡ bộ lỗi; ghi nguồn.

**(2) Triển khai code**

- Viết các hàm trong `chia_nhom.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH10`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-10 rồi chép các tệp vào kho: `chia_nhom.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-2 cho phần phản biện (được hỏi AI, kết luận phải có bộ dữ liệu tự chạy); AI-1 cho phần nghiên cứu.
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
