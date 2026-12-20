# Đối soát chuyến đi và thanh toán cuối ngày của Xanh SM

### 1. Bối cảnh & Vấn đề

![Kế toán đối chiếu hàng trăm nghìn chuyến với hàng trăm nghìn giao dịch để tìm khoản thu thiếu, thu nhầm và thu trùng.](minh_hoa.png)

*Kế toán đối chiếu hàng trăm nghìn chuyến với hàng trăm nghìn giao dịch để tìm khoản thu thiếu, thu nhầm và thu trùng.*

Bạn là kỹ sư phần mềm trong nhóm tài chính của Xanh SM.

Cuối mỗi ngày, bộ phận kế toán **đối soát** hai nguồn dữ liệu độc lập: nhật ký chuyến đi (do ứng dụng tài xế gửi về) và nhật ký thanh toán (do cổng thanh toán gửi về). Hai nguồn này lệch nhau vì nhiều lý do: mạng chập chờn làm ứng dụng gửi lại cùng một chuyến, cổng thanh toán trừ tiền hai lần, hoặc có giao dịch gắn nhầm mã chuyến. Mỗi lệch phải được phát hiện trước giờ chốt sổ để hoàn tiền cho khách hoặc thu lại tiền.

Mã chuyến có dạng `CX` và các chữ số; dữ liệu từ ứng dụng bản cũ có thể có chữ thường, khoảng trắng nên phải chuẩn hóa bằng `normalize` (có sẵn). Một ngày ở Hà Nội có khoảng 200.000 chuyến và 200.000 giao dịch.

Báo cáo đối soát được gửi cho ba nhóm khác nhau: chăm sóc khách hàng (hoàn tiền các khoản thu trùng), tài xế (truy thu các chuyến chưa thanh toán) và cổng thanh toán (kiểm tra các giao dịch gắn sai mã). Mỗi nhóm xử lý danh sách theo thứ tự thời gian, nên các danh sách trong báo cáo phải giữ đúng thứ tự xuất hiện, và mỗi mã chỉ được xuất hiện một lần trong một danh sách để không bị xử lý hai lần.

### 2. Yêu cầu nghiệp vụ

**2.1. `reconcile(trips, payments)`**: `trips` là list mã chuyến (có thể lặp do gửi lại); `payments` là list cặp `(mã chuyến, số tiền)`. Trả dict có đúng ba khóa:

- `"chua_thanh_toan"`: chuyến có trong `trips` nhưng không có thanh toán nào, theo thứ tự xuất hiện lần đầu trong `trips`, mỗi mã một lần.
- `"khong_co_chuyen"`: mã có thanh toán nhưng không có trong `trips`, theo thứ tự xuất hiện lần đầu trong `payments`, mỗi mã một lần.
- `"thanh_toan_trung"`: mã có từ **hai** thanh toán trở lên (dù có chuyến hay không), theo thứ tự xuất hiện lần đầu trong `payments`, mỗi mã một lần.

**2.2. `report(result)`**: list ba dòng theo đúng thứ tự trên:

```plaintext
Chưa thanh toán (2): CX0002, CX0004
Thanh toán không có chuyến (0): không có
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Chuyến gửi lại.** Một mã xuất hiện nhiều lần trong `trips` chỉ là **một** chuyến: không được báo trùng, không được liệt kê hai lần.

**Bẫy 2 — Thanh toán trùng.** Mã có ba thanh toán chỉ xuất hiện một lần trong `"thanh_toan_trung"`; mã vừa trùng vừa không có chuyến xuất hiện ở cả hai danh sách.

**Bẫy 3 — Mã viết khác kiểu.** `cx0003 ` trong `trips` và `CX0003` trong `payments` là cùng một chuyến.

**Bẫy 4 — Ngày không có dữ liệu.** Một hoặc cả hai list rỗng; dòng báo cáo ghi `không có`.

**Bẫy 5 — Ngày lớn.** 200.000 chuyến và 200.000 thanh toán: xong trong 2 giây. Mọi kiểm tra "có trong nguồn kia không" phải là tra cứu trung bình O(1).

**Kịch bản chạy thử.** Chạy `python doi_soat.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Chưa thanh toán (2): CX0002, CX0004
Thanh toán không có chuyến (1): CX0009
Thanh toán trùng (2): CX0001, CX0009
Ngày lớn: 1000 1000 0
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm hoặc phương thức, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế giải pháp: cần những cấu trúc phụ nào (set, dict, list) để vừa tra nhanh vừa giữ thứ tự? Mỗi cấu trúc lưu gì?
- Chạy tay `reconcile` trên dữ liệu của kịch bản: ghi các cấu trúc phụ sau khi duyệt xong `trips` và sau khi duyệt xong `payments`.
- Vì sao không thể trả `list(set(...))` cho ba danh sách? Cho ví dụ thứ tự bị sai.
- Nếu tra "có thanh toán không" bằng `in` trên list mã thanh toán, ngày 200.000 chuyến tốn khoảng bao nhiêu phép so sánh?
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật của bài làm.
- Độ phức tạp: ghi Big-O thời gian và bộ nhớ phụ của từng hàm, phương thức theo kích thước dữ liệu, kèm lý do.

**(2) Triển khai code**

- Viết thân các hàm, phương thức còn trống trong `doi_soat.py`. Không đổi tên, tham số, thông báo; hàm, lớp ghi "Có sẵn" giữ nguyên; được thêm thuộc tính và hàm phụ.
- Không dùng `collections`; được dùng `dict`, `set`, `list`.
- Xử lý đủ 5 bẫy ở mục 3; `python doi_soat.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở những chỗ quyết định độ phức tạp.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex10`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-10 rồi chép các tệp vào kho: `doi_soat.py`, `test_doi_soat.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `doi_soat.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
