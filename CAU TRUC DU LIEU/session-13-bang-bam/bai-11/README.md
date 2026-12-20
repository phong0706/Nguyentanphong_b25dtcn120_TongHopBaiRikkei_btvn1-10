# Phát hiện nhiều tài khoản trên một thiết bị cho Xanh SM

### 1. Bối cảnh & Vấn đề

![Một điện thoại, nhiều tài khoản mới: nhóm chống gian lận cần biết thiết bị nào đáng ngờ trước khi mã ưu đãi bị dùng hết.](minh_hoa.png)

*Một điện thoại, nhiều tài khoản mới: nhóm chống gian lận cần biết thiết bị nào đáng ngờ trước khi mã ưu đãi bị dùng hết.*

Bạn là kỹ sư phần mềm trong nhóm chống gian lận của Xanh SM.

Mỗi tài khoản khách hàng mới được tặng mã giảm giá cho chuyến đầu. Nhóm chống gian lận phát hiện một số người tạo **nhiều tài khoản trên cùng một điện thoại** để nhận ưu đãi nhiều lần, gây thiệt hại hàng trăm triệu đồng mỗi tháng. Dữ liệu đầu vào là nhật ký đăng nhập: list các cặp `(mã tài khoản, mã thiết bị)`, theo thứ tự thời gian. Một tài khoản đăng nhập lại nhiều lần trên cùng thiết bị là bình thường và chỉ được tính **một lần**.

Mã tài khoản dạng `KH...`, mã thiết bị dạng `DEV-...`; cả hai có thể bị ghi chữ thường hoặc có khoảng trắng do khác phiên bản ứng dụng, nên phải chuẩn hóa (bỏ khoảng trắng hai đầu, chữ in hoa) trước khi so sánh. Mã khách trong bài là mã giả định.

Kết quả được dùng theo hai cách: danh sách thiết bị đáng ngờ được gửi cho nhóm chống gian lận xem xét bằng tay, còn danh sách tài khoản đáng ngờ được tạm khóa ưu đãi tự động. Vì khóa ưu đãi ảnh hưởng tới khách thật, ngưỡng `limit` do nhóm chống gian lận chọn và phải hợp lệ; một tài khoản không được bị liệt kê hai lần, và thứ tự trong kết quả phải ổn định giữa các lần chạy để hai người xem cùng một danh sách.

### 2. Yêu cầu nghiệp vụ

**2.1. `shared_devices(logins, limit)`**: trả dict `thiết bị -> list tài khoản khác nhau` (thứ tự tài khoản gặp lần đầu trên thiết bị đó), chỉ gồm thiết bị có **ít nhất** `limit` tài khoản; thứ tự thiết bị là thứ tự thiết bị xuất hiện lần đầu trong nhật ký. `limit` nhỏ hơn 2 báo:

```plaintext
ValueError: Ngưỡng phải từ 2 trở lên
```

**2.2. `suspicious_accounts(logins, limit)`**: list tài khoản trên các thiết bị đáng ngờ, mỗi tài khoản một lần, theo thứ tự xuất hiện trong kết quả của `shared_devices`.

**2.3. `alert_lines(logins, limit)`**: mỗi thiết bị đáng ngờ một dòng, hoặc một dòng duy nhất khi không có:

```plaintext
Thiết bị DEV-A1: 3 tài khoản (KH001, KH003, KH004)
Không có thiết bị đáng ngờ
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đăng nhập lại.** Cùng tài khoản đăng nhập nhiều lần trên cùng thiết bị chỉ tính một tài khoản (gợi ý: một cặp tài khoản, thiết bị là một khóa hashable).

**Bẫy 2 — Viết khác kiểu.** `dev-a1`, `DEV-A1 ` và `DEV-A1` là một thiết bị; `kh006` và `KH006` là một tài khoản.

**Bẫy 3 — Tài khoản ở nhiều thiết bị.** Một tài khoản có mặt trên hai thiết bị đáng ngờ chỉ xuất hiện một lần trong `suspicious_accounts`.

**Bẫy 4 — Ngưỡng sai và nhật ký rỗng.** `limit` là 1, 0 hoặc âm báo lỗi; nhật ký rỗng cho dict rỗng, list rỗng, dòng `Không có thiết bị đáng ngờ`.

**Bẫy 5 — Dữ liệu lớn.** 400.000 lượt đăng nhập trên 50.000 thiết bị: xong trong 3 giây.

**Kịch bản chạy thử.** Chạy `python thiet_bi_chung.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Thiết bị DEV-A1: 3 tài khoản (KH001, KH003, KH004)
Thiết bị DEV-B7: 3 tài khoản (KH002, KH006, KH005)
Khóa khuyến mãi (ngưỡng 2): ['KH001', 'KH003', 'KH004', 'KH002', 'KH006', 'KH005']
Ngưỡng 1: Ngưỡng phải từ 2 trở lên
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm hoặc phương thức, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế giải pháp: dùng cấu trúc nào để biết "tài khoản này đã được tính trên thiết bị này chưa" với chi phí trung bình O(1)? Vì sao khóa là tuple mà không phải list?
- Chạy tay `shared_devices(logins, 3)` trên nhật ký của kịch bản: ghi các cấu trúc phụ sau mỗi lượt đăng nhập.
- So sánh hai cách kiểm tra đăng nhập lại: `account in accounts_of[device]` (list) và tra trên set các cặp. Với một thiết bị có m tài khoản, mỗi cách tốn bao nhiêu?
- Vì sao kiểm tra `limit` phải nằm ở đầu hàm?
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật của bài làm.
- Độ phức tạp: ghi Big-O thời gian và bộ nhớ phụ của từng hàm, phương thức theo kích thước dữ liệu, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm, phương thức còn trống trong `thiet_bi_chung.py`. Không đổi tên, tham số, thông báo; hàm, lớp ghi "Có sẵn" giữ nguyên; được thêm thuộc tính và hàm phụ.
- Không dùng `collections`; được dùng `dict`, `set`, `list`, tuple; được dùng `setdefault`.
- Xử lý đủ 5 bẫy ở mục 3; `python thiet_bi_chung.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở những chỗ quyết định độ phức tạp.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex11`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-11 rồi chép các tệp vào kho: `thiet_bi_chung.py`, `test_thiet_bi_chung.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `thiet_bi_chung.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
