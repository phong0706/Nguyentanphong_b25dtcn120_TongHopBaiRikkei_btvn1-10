# Bảng "Top bán chạy" cập nhật theo từng đơn trong ngày sale Lazada

### 1. Bối cảnh & Vấn đề

![Hàng trăm nghìn đơn mỗi giờ; bảng Top bán chạy phải đổi sau từng đơn mà không xếp lại cả nghìn sản phẩm.](minh_hoa.png)

*Hàng trăm nghìn đơn mỗi giờ; bảng Top bán chạy phải đổi sau từng đơn mà không xếp lại cả nghìn sản phẩm.*

Bạn là kỹ sư phần mềm phụ trách bảng **"Top bán chạy"** trong ngày sale lớn của Lazada.

Trong ngày sale, màn hình lớn ở trung tâm điều hành và trang chủ hiện **k sản phẩm bán chạy nhất** tính tới thời điểm hiện tại, cập nhật **sau mỗi đơn**. Mỗi đơn cho biết mã sản phẩm và số lượng; tổng đã bán của một sản phẩm chỉ tăng. Có hàng chục nghìn sản phẩm và hàng trăm nghìn đơn mỗi giờ, nên không thể xếp lại cả bảng sau mỗi đơn: một lần xếp lại bằng thuật toán đã học là cỡ n² phép so sánh.

Quy tắc xếp: bán **nhiều hơn** đứng trước; bằng nhau thì **mã nhỏ hơn** đứng trước. Một sản phẩm đã rơi khỏi top vẫn có thể quay lại khi bán thêm.

Bạn phụ trách trọn tính năng: tự thiết kế cách lưu để mỗi đơn chỉ tốn khoảng **k** bước cho phần xếp hạng (k nhỏ, ví dụ 10), không phụ thuộc số sản phẩm. Không dùng `sort()`, `sorted()`, `heapq` trong `top_ban_chay.py`.

### 2. Yêu cầu nghiệp vụ

**2.1. `TopSellers(k)`**: tạo bảng giữ k sản phẩm dẫn đầu; `k <= 0` thì báo `ValueError`.

**2.2. `record(code, qty)`**: ghi một đơn; `qty` phải là số nguyên dương. Thông báo:

```plaintext
Đã ghi SP101 +4 (tổng 6)
Số lượng không hợp lệ: 0
```

**2.3. `top()`**: list dòng dạng `1. SP101: 6 đã bán`, tối đa k dòng, theo đúng thứ tự xếp.

**2.4. `rank(code)`**: `SP412 đang ở top 3`, `SP330 ngoài top 3 (tổng 1)` hoặc `Chưa có SP999`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Số lượng sai.** `0`, số âm, số thực (`1.5`) bị từ chối; tổng và bảng không đổi.

**Bẫy 2 — Một sản phẩm nhiều đơn.** Sản phẩm đã ở trong top nhận thêm đơn: chỉ đổi vị trí, **không xuất hiện hai lần**.

**Bẫy 3 — Bằng nhau.** Ba sản phẩm cùng 3 đã bán với k = 2: hai mã nhỏ nhất ở lại.

**Bẫy 4 — Rơi khỏi top rồi quay lại.** Sản phẩm `C` bị đẩy ra ngoài, bán thêm một cái thì lên hạng 1; `rank` báo đúng cả lúc ở ngoài lẫn lúc ở trong.

**Bẫy 5 — 100.000 đơn, 5.000 sản phẩm, k = 10.** Xong trong 3 giây, top đúng như khi tính lại từ đầu.

**Kịch bản chạy thử.** Chạy `python top_ban_chay.py` phải in ra đúng:

```plaintext
Đã ghi SP101 +2 (tổng 2)
Đã ghi SP205 +5 (tổng 5)
Đã ghi SP330 +1 (tổng 1)
Đã ghi SP101 +4 (tổng 6)
Đã ghi SP412 +3 (tổng 3)
Số lượng không hợp lệ: 0
Đã ghi SP412 +2 (tổng 5)
Số lượng không hợp lệ: -1
1. SP101: 6 đã bán
2. SP205: 5 đã bán
3. SP412: 5 đã bán
SP330 ngoài top 3 (tổng 1) | SP412 đang ở top 3 | Chưa có SP999
k phải dương
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng phương thức, trong trường hợp thường và trong từng bẫy.
- Thiết kế: lưu những gì để vừa cộng dồn tổng nhanh, vừa giữ top k luôn đã xếp? Giải thuật `record` từng bước và lưu đồ; vì sao chỉ cần một lượt chèn (Lesson 03) trên list k phần tử?
- Chứng minh ngắn: vì sao một sản phẩm ngoài top chỉ có thể vào top đúng lúc nó nhận đơn mới (gợi ý: tổng chỉ tăng)?
- Chạy tay tám đơn của kịch bản: ghi tổng của từng sản phẩm và list top sau mỗi đơn.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi và kết quả chạy thật.
- Độ phức tạp của `record`, `top`, `rank` theo k và số sản phẩm n; so với xếp lại cả bảng sau mỗi đơn.

**(2) Triển khai code**

- Viết thân các phương thức trong `top_ban_chay.py`. Không đổi tên, tham số, thông báo; được thêm thuộc tính và hàm phụ.
- Không dùng `sort()`, `sorted()`, `heapq` trong `top_ban_chay.py`.
- Xử lý đủ 5 bẫy; `python top_ban_chay.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ quyết định độ phức tạp.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu `heapq.nlargest` (cấu trúc heap được học ở học phần sau): nó trả về gì, độ phức tạp ra sao so với xếp cả bảng.
- Tạo `nghien_cuu.py`: với 100.000 đơn ngẫu nhiên, đo ba cách tìm top 10 bằng `timeit`: `TopSellers` cập nhật theo đơn; tính tổng rồi `sorted(...)[:10]`; tính tổng rồi `heapq.nlargest`. Lưu ý quy tắc bằng nhau theo mã.
- Kết luận gửi nhóm: cách nào hợp cho màn hình cập nhật theo từng đơn, cách nào hợp cho báo cáo cuối ngày. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex18`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-18 rồi chép các tệp vào kho: `top_ban_chay.py`, `test_top_ban_chay.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `top_ban_chay.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
