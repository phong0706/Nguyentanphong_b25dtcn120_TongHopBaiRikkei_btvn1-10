# Gợi ý combo hai dịch vụ dùng hết voucher trên iVIVU

### 1. Bối cảnh & Vấn đề

![Khách có nhiều voucher; hệ thống gợi ý ngay một cặp dịch vụ dùng hết từng voucher.](minh_hoa.png)

*Khách có nhiều voucher; hệ thống gợi ý ngay một cặp dịch vụ dùng hết từng voucher.*

Bạn là kỹ sư phần mềm trong nhóm thanh toán của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Mỗi đơn đặt phòng được tặng một **voucher dịch vụ** (nghìn đồng), chỉ dùng được cho **đúng hai dịch vụ khác nhau** có tổng giá **bằng đúng** giá trị voucher. Nhiều khách bỏ voucher vì không tự tìm được cặp dịch vụ, nên màn hình thanh toán cần mục "Gợi ý combo": với mỗi voucher của khách, hiện ngay một cặp dịch vụ dùng hết voucher.

Danh sách dịch vụ của khách sạn là list các bộ `(tên, giá)` theo **thứ tự hiển thị** (khách sạn tự sắp theo ý muốn quảng bá), không được xếp lại. Khách sạn lớn có tới 100.000 dòng dịch vụ (gộp theo ngày và khung giờ), một khách có thể có 30 voucher, nên lời giải vét cạn O(n²) của Lesson 01 quá chậm. Theo quy trình tối ưu, nhóm vẫn **giữ vét cạn làm bản đối chiếu** và viết bản chạy thật bằng **bảng băm duyệt một lượt** (Lesson 03).

### 2. Yêu cầu nghiệp vụ

**2.1. `find_combo_brute(prices, voucher)`**: vét cạn, trả `(i, j)` đầu tiên theo thứ tự hai vòng lặp, `i < j`; không có thì `None`.

**2.2. `find_combo_hash(prices, voucher)`**: duyệt một lượt với từ điển, trả một cặp `(i, j)` hợp lệ với `i < j`; không có thì `None`. Khi nhiều dịch vụ cùng giá, từ điển giữ **vị trí đầu tiên** của giá đó.

**2.3. `suggest(services, voucher)`**: dùng `find_combo_hash`, trả `Voucher 730: Spa + Tour nửa ngày (480 + 250)` (tên theo thứ tự vị trí nhỏ trước) hoặc `Voucher 960: chưa có combo phù hợp`.

**2.4. `suggest_all(services, vouchers)`**: list dòng gợi ý theo thứ tự voucher, thêm dòng cuối `Có combo: <số voucher có combo>/<tổng số voucher> voucher`.

Hàm `clean_prices` (có sẵn) lấy list giá từ danh sách dịch vụ.

Lưu ý: voucher 730 có hai combo đúng, "Bữa tối + Massage chân" (320 + 410) và "Spa + Tour nửa ngày" (480 + 250). Vét cạn gặp cặp thứ nhất trước, còn duyệt một lượt gặp cặp thứ hai trước vì dịch vụ thứ hai của nó (vị trí 4) đứng sớm hơn. Cả hai đều hợp lệ; màn hình dùng kết quả của `find_combo_hash`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Ghép với chính nó.** Chỉ có một dịch vụ 480 thì voucher 960 không có combo. Hai dịch vụ khác nhau cùng giá 250 thì voucher 500 **có** combo.

**Bẫy 2 — Dịch vụ chưa có giá.** Dữ liệu khách sạn có dòng giá 0 hoặc âm (chưa nhập giá). Các dòng này **không được tham gia combo** ở cả hai hàm: voucher 150 không được ghép "Đưa đón sân bay 150" với "Thuê xe máy 0".

**Bẫy 3 — Rỗng.** Khách sạn chưa có dịch vụ: mọi voucher đều `chưa có combo phù hợp`. Khách không có voucher: chỉ có dòng tổng `Có combo: 0/0 voucher`.

**Bẫy 4 — Hai hàm phải cùng kết luận.** Với mọi dữ liệu, `find_combo_hash` trả `None` đúng khi `find_combo_brute` trả `None`; khi có cặp, hai hàm có thể trả hai cặp khác nhau nhưng đều phải hợp lệ.

**Bẫy 5 — Dữ liệu lớn.** 100.000 dịch vụ, 30 voucher: `suggest_all` xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python combo_voucher.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Voucher 730: Spa + Tour nửa ngày (480 + 250)
Voucher 500: Tour nửa ngày + Tour đêm (250 + 250)
Voucher 960: chưa có combo phù hợp
Voucher 150: chưa có combo phù hợp
Voucher 1080: Spa + Bữa tối trên du thuyền (480 + 600)
Có combo: 3/5 voucher
['Voucher 500: chưa có combo phù hợp', 'Có combo: 0/1 voucher']
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Áp dụng quy trình bốn bước của Lesson 01: (1) lời giải vét cạn; (2) phần việc lặp thừa của nó; (3) kỹ thuật được chọn và lý do không chọn hai con trỏ; (4) cách đối chiếu.
- Giải thuật `find_combo_hash` từng bước (B1, B2, …) và lưu đồ; chạy tay với voucher 730 và 500 trên kịch bản, ghi nội dung từ điển sau từng bước.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay) và kết quả chạy thật của **cả hai hàm**.
- Độ phức tạp thời gian và bộ nhớ phụ của hai hàm; ước lượng số cặp vét cạn phải xét với n = 100.000.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `combo_voucher.py`. Không đổi tên, tham số, chuỗi thông báo; hàm ghi "Có sẵn" giữ nguyên; được thêm hàm phụ.
- `find_combo_hash` chỉ có một vòng lặp, tra trước ghi sau, không xếp lại danh sách; không dùng `collections`.
- Xử lý đủ 5 bẫy ở mục 3; `python combo_voucher.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ tra, chỗ ghi và chỗ bỏ qua dịch vụ chưa có giá.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex09`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-09 rồi chép các tệp vào kho: `combo_voucher.py`, `test_combo_voucher.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `combo_voucher.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
