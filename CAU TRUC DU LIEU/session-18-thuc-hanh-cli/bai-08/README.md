# Hệ thống hàng chờ xử lý yêu cầu hoàn hàng của Lazada

### 1. Bối cảnh & Vấn đề

![Nhân viên chăm sóc khách hàng Lazada xử lý yêu cầu hoàn hàng theo ưu tiên](minh_hoa.png)

*Nhân viên chăm sóc khách hàng Lazada xử lý yêu cầu hoàn hàng theo ưu tiên*

Bộ phận chăm sóc khách hàng của **Lazada** xử lý yêu cầu hoàn hàng theo thứ tự ưu tiên: **khách VIP** trước, rồi yêu cầu **chờ lâu** hơn, rồi **giá trị đơn** lớn hơn, cuối cùng theo mã yêu cầu. Mỗi ca, trưởng ca lấy k yêu cầu đầu tiên để giao cho nhân viên.

Hai nhóm kỹ sư tranh luận: nhóm thứ nhất muốn **tự viết Merge sort** với một hàm so sánh từng tiêu chí (dễ thêm luật phức tạp sau này), nhóm thứ hai muốn dùng **`sorted` với khóa tuple** (Session 17). Trưởng nhóm yêu cầu cài **cả hai giải pháp** cùng giao diện, đổi được giữa chừng, và **đo** để quyết định.

Bạn xây dựng module **"Lazada Return Queue CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_queue()` có 6 yêu cầu `(mã, VIP, số ngày chờ, giá trị nghìn đồng)`. `rank_v1` (Merge sort tự viết dùng `comes_first`, so từng tiêu chí bằng `if`) và `rank_v2` (một lần `sorted` với khóa tuple, không `reverse`) trả list mới cùng thứ tự.

**Chức năng 1 — Xem hàng chờ theo ưu tiên** (giải pháp đang dùng).

**Chức năng 2 — Thêm yêu cầu** (kiểm tra theo thứ tự: mã, trùng mã, VIP `c`/`k`, số ngày 0–60, giá trị 1–100.000).

**Chức năng 3 — Xử lý k yêu cầu**: lấy k yêu cầu đầu theo ưu tiên, xóa khỏi hàng chờ (còn lại giữ thứ tự gửi), in `Còn <n> yêu cầu`.

**Chức năng 4 — Chọn giải pháp** (bắt đầu với giải pháp 1).

**Chức năng 5 — Đo** n = 5.000, 10.000, 20.000.

**Chức năng 6 — Thoát.**

Thông báo lỗi (in sau `Lỗi: `): `Mã yêu cầu phải có dạng RT và 4 chữ số`, `Mã yêu cầu đã có: <mã>`, `Khách VIP phải nhập c hoặc k`, `Số ngày chờ phải từ 0 đến 60`, `Giá trị đơn phải từ 1 đến 100000 (nghìn đồng)`, `Số yêu cầu phải từ 1 đến <n>`, `Không còn yêu cầu nào`, `Giải pháp phải là 1 hoặc 2`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== LAZADA - YÊU CẦU HOÀN HÀNG =====
1. Xem hàng chờ theo ưu tiên
2. Thêm yêu cầu
3. Xử lý k yêu cầu
4. Chọn giải pháp
5. Đo so sánh hai giải pháp
6. Thoát
Chọn chức năng (1-6): 1
1. RT1006 | VIP | chờ 4 ngày | 300k
2. RT1002 | VIP | chờ 2 ngày | 1200k
3. RT1004 | VIP | chờ 2 ngày | 1200k
4. RT1005 | thường | chờ 7 ngày | 150k
5. RT1003 | thường | chờ 5 ngày | 980k
6. RT1001 | thường | chờ 5 ngày | 450k

[menu chính]
Chọn chức năng (1-6): 2
Mã yêu cầu: RT1007
Khách VIP (c/k): k
Số ngày chờ: 3
Giá trị đơn (nghìn đồng): 100
Đã thêm RT1007

[menu chính]
Chọn chức năng (1-6): 2
Mã yêu cầu: RT1008
Khách VIP (c/k): có
Số ngày chờ: 1
Giá trị đơn (nghìn đồng): 1
Lỗi: Khách VIP phải nhập c hoặc k

[menu chính]
Chọn chức năng (1-6): 4
1. Merge sort tự viết
2. sorted với khóa tuple
Chọn giải pháp (1-2): 2
Đang dùng giải pháp 2

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

Chức năng 5 in dạng sau (máy soạn đề, Python 3.13.18):

```plaintext
n | giải pháp 1 (ms) | giải pháp 2 (ms)
5000 | 11.1 | 1.8
10000 | 24.8 | 4.7
20000 | 62.1 | 9.9
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Bằng nhau ba tiêu chí.** `RT1002` và `RT1004` cùng VIP, cùng 2 ngày, cùng 1.200 nghìn: mã nhỏ trước ở cả hai giải pháp.

**Bẫy 2 — Hai giải pháp cùng kết quả.** 200 hàng chờ ngẫu nhiên có nhiều yêu cầu bằng nhau ở vài tiêu chí.

**Bẫy 3 — Ba tiêu chí giảm dần, một tiêu chí tăng dần.** Không dùng `reverse=True` (sẽ đảo cả mã); trong `comes_first`, `<=` ở tiêu chí cuối giữ Merge sort ổn định.

**Bẫy 4 — Xử lý yêu cầu.** k sai, hàng chờ trống; yêu cầu còn lại giữ thứ tự gửi; xếp không sửa hàng chờ.

**Bẫy 5 — Dữ liệu lớn.** Giải pháp 1 xếp 20.000 yêu cầu trong 3 giây.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Đề xuất hai giải pháp (ý tưởng, hình xếp 6 yêu cầu mẫu, mã giả); `comes_first` so từng tiêu chí, khóa tuple của giải pháp 2; giải thích `not r[1]` đưa VIP lên trước.
- Bảng so sánh 5 tiêu chí (tốc độ, bộ nhớ, độ dễ đọc, dễ bảo trì khi thêm luật, phù hợp bối cảnh) kèm số đo chức năng 5 trên máy bạn; vì sao `sorted` nhanh hơn dù cùng O(n log n) (gợi ý: phần lớn chạy trong mã C của CPython); chọn giải pháp và giải thích.

**(2) Triển khai code**

- Viết các hàm trong `hoan_hang.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 5 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session18_TH08`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-18-thuc-hanh-cli/bai-08 rồi chép các tệp vào kho: `hoan_hang.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
