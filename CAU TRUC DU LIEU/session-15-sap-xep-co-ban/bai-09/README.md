# Bảng xếp hạng "Shop nổi bật" của Lazada

### 1. Bối cảnh & Vấn đề

![Điểm đánh giá đổi liên tục; bảng Shop nổi bật phải luôn đúng hạng mà không xếp lại cả nghìn shop.](minh_hoa.png)

*Điểm đánh giá đổi liên tục; bảng Shop nổi bật phải luôn đúng hạng mà không xếp lại cả nghìn shop.*

Bạn là kỹ sư phần mềm trong nhóm chăm sóc người bán của Lazada.

Mỗi tuần, trang **"Shop nổi bật"** hiện các shop có điểm đánh giá (0 đến 5 sao) cao nhất. Điểm của một shop thay đổi liên tục khi có đánh giá mới, và trang phải luôn đúng thứ tự mà không xếp lại toàn bộ hàng nghìn shop sau mỗi thay đổi. Nhóm quyết định giữ bảng **luôn ở trạng thái đã xếp**: thêm hay đổi điểm một shop chỉ cần **chèn** shop đó vào đúng chỗ, đúng ý tưởng một lượt Insertion sort (Lesson 03). Mã shop trong bài là mã giả định.

Shop nằm trong 10 hạng đầu được gắn huy hiệu và ưu tiên hiện trên trang chủ, nên một shop bị xếp sai hạng hoặc bị hiện hai lần sẽ làm shop khác mất đơn, và bộ phận chăm sóc người bán sẽ nhận khiếu nại ngay trong ngày.

Quy tắc xếp hạng: **điểm cao đứng trước**; hai shop **cùng điểm** thì shop có **mã nhỏ hơn** (so sánh chuỗi) đứng trước. Không dùng `sort()`, `sorted()` cho bảng.

Mã shop hợp lệ có dạng `SL` theo sau là **đúng 3 chữ số**, ví dụ `SL101`. Nhân viên nhập mã bằng tay nên mã có thể có khoảng trắng hoặc chữ thường; mọi mã phải qua `normalize` (có sẵn) trước khi kiểm tra hay tra cứu. Hàm `is_valid_code` (có sẵn) kiểm tra mã đã chuẩn hóa.

### 2. Yêu cầu nghiệp vụ

**2.1. `add(code, rating)`**: thêm shop mới. Kiểm tra theo thứ tự: mã, điểm, trùng. Thông báo:

```plaintext
Đã thêm SL101: 4.6 sao
Mã không hợp lệ: SL1A4
Điểm không hợp lệ: 5.3
Shop đã có: SL101
```

**2.2. `update(code, rating)`**: đổi điểm của shop đã có và đưa shop về đúng hạng mới. Kiểm tra điểm **trước**, rồi mới tra shop:

```plaintext
Đã cập nhật SL105: 3.8 -> 4.95 sao
Điểm không hợp lệ: 7
Không có shop SL999
```

**2.3. `top(k)`**: list k dòng đầu bảng, dạng `1. SL102 4.9 sao`. `k` lớn hơn số shop thì trả về cả bảng; `k <= 0` trả về `[]`.

**2.4. `rank_of(code)`**: `SL103 đứng thứ 2/4` (hạng/số shop), hoặc `Không có shop SL777`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Mã viết khác kiểu.** `" sl103 "` và `"SL103"` là một shop; thông báo luôn in mã đã chuẩn hóa. `SL10`, `SL1A4`, `SL1001` là mã không hợp lệ.

**Bẫy 2 — Cùng điểm.** Ba shop `SL109`, `SL101`, `SL105` cùng 4.6 sao, thêm theo đúng thứ tự đó: bảng phải là `SL101`, `SL105`, `SL109`.

**Bẫy 3 — Điểm ngoài khoảng.** Điểm âm hoặc lớn hơn 5 bị từ chối ở cả `add` và `update`; bảng không đổi.

**Bẫy 4 — Đổi điểm làm đổi hạng.** Shop từ cuối bảng lên đầu, hoặc từ đầu xuống cuối: shop phải nằm đúng hạng mới, **không xuất hiện hai lần**, số shop không đổi.

**Bẫy 5 — Dữ liệu lớn.** 1.000 shop và 2.000 lần cập nhật điểm: xong trong 3 giây và bảng đúng thứ tự.

**Kịch bản chạy thử.** Chạy `python xep_hang_shop.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Đã thêm SL101: 4.6 sao
Đã thêm SL102: 4.9 sao
Đã thêm SL103: 4.6 sao
Mã không hợp lệ: SL1A4
Điểm không hợp lệ: 5.3
Shop đã có: SL101
Đã thêm SL105: 3.8 sao
1. SL102 4.9 sao
2. SL101 4.6 sao
3. SL103 4.6 sao
Đã cập nhật SL105: 3.8 -> 4.95 sao
Không có shop SL999
SL103 đứng thứ 4/4 | SL105 đứng thứ 1/4
[] 4
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng phương thức, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Thiết kế: lưu những gì để vừa giữ bảng đã xếp, vừa kiểm tra "shop đã có" nhanh? Viết hàm so sánh "cặp a đứng trước cặp b" bằng lời và bằng mã giả.
- Giải thuật `update` từng bước (B1, B2, …) và vẽ lưu đồ. Vì sao phải bỏ shop khỏi bảng trước khi chèn lại?
- Chạy tay bảy lệnh `add` của kịch bản: ghi bảng sau mỗi lệnh thành công.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật của bài làm.
- Độ phức tạp: Big-O thời gian và bộ nhớ phụ của `add`, `update`, `top`, `rank_of` theo số shop n, kèm lý do. So với cách xếp lại cả bảng bằng Insertion sort sau mỗi lần cập nhật.

**(2) Triển khai code**

- Viết thân các phương thức còn trống trong `xep_hang_shop.py`. Không đổi tên, tham số, thông báo; hàm ghi "Có sẵn" giữ nguyên; được thêm thuộc tính và hàm phụ.
- Không dùng `sort()`, `sorted()`, `insert()` cho bảng xếp hạng.
- Xử lý đủ 5 bẫy ở mục 3; `python xep_hang_shop.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 6 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở những chỗ quyết định độ phức tạp.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex09`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-09 rồi chép các tệp vào kho: `xep_hang_shop.py`, `test_xep_hang_shop.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `xep_hang_shop.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
