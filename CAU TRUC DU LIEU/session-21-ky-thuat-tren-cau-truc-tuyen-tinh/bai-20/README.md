# Cảnh báo khoảng giờ cao điểm đặt phòng trên iVIVU

### 1. Bối cảnh & Vấn đề

![Tổng đài cần biết từ mấy giờ đến mấy giờ lượng đặt phòng dồn dập để xếp thêm người trực.](minh_hoa.png)

*Tổng đài cần biết từ mấy giờ đến mấy giờ lượng đặt phòng dồn dập để xếp thêm người trực.*

Bạn là kỹ sư phần mềm trong nhóm vận hành hệ thống của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Mỗi mùa cao điểm, tổng đài chăm sóc khách hàng của iVIVU cần biết trước **khoảng giờ nào trong ngày** lượng đặt phòng dồn dập để xếp thêm người trực. Nhóm vận hành có số **lượt đặt phòng theo từng giờ** (giờ 0 đến giờ 23 của một ngày, hoặc dài hơn với dữ liệu cả mùa). Quy ước của tổng đài: một **cửa sổ `k` giờ liên tiếp** là cao điểm khi tổng lượt đặt trong cửa sổ **lớn hơn hoặc bằng** ngưỡng. Nhiều cửa sổ cao điểm chồng lên nhau hoặc nối liền nhau phải được báo thành **một khoảng** duy nhất, để điều phối viên đọc được ngay "từ mấy giờ đến mấy giờ".

Bản tính tay hiện tại cộng lại từng cửa sổ; với dữ liệu cả mùa (300.000 giờ gộp từ nhiều khu vực, cửa sổ 50.000 giờ) thì không chạy nổi. Bạn cần dùng **cửa sổ trượt** (Lesson 04) và viết thêm bước gộp khoảng.

### 2. Yêu cầu nghiệp vụ

**2.1. `window_sums(counts, k)`**: tổng của mọi cửa sổ `k` giờ liên tiếp, tính bằng cửa sổ trượt (mỗi bước thêm một giờ mới, bỏ một giờ cũ). Phần tử thứ `s` là tổng của các giờ `s` đến `s + k - 1`.

**2.2. `hot_windows(counts, k, threshold)`**: các vị trí bắt đầu `s` của cửa sổ có tổng `>= threshold`, tăng dần.

**2.3. `merge_alerts(starts, k)`**: gộp các cửa sổ cao điểm thành list các khoảng `(giờ đầu, giờ cuối)`, tính cả hai đầu. Hai cửa sổ **chồng lên nhau** hoặc **nối liền nhau** (cửa sổ sau bắt đầu ngay sau giờ cuối của khoảng trước) thuộc cùng một khoảng.

**2.4. `alert_report(counts, k, threshold)`**: `Cao điểm (3 giờ, ngưỡng 200): 8h-12h, 18h-21h`; không có khoảng nào: `Cao điểm (3 giờ, ngưỡng 500): không có`; `k` không hợp lệ: `Cửa sổ 25 giờ không hợp lệ`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cửa sổ không hợp lệ.** `k <= 0`, `k` lớn hơn số giờ, dữ liệu rỗng: `window_sums` và `hot_windows` trả list rỗng; báo cáo in dòng không hợp lệ.

**Bẫy 2 — Cửa sổ bằng cả dữ liệu, tổng bằng đúng ngưỡng.** `k` bằng số giờ cho đúng một cửa sổ; tổng **bằng** ngưỡng vẫn là cao điểm.

**Bẫy 3 — Nối liền thì gộp, cách một giờ thì không.** Với `k = 3`: cửa sổ bắt đầu ở 0 và 3 (giờ 0–2 và 3–5) gộp thành `(0, 5)`; bắt đầu ở 0 và 4 (giờ 0–2 và 4–6) là hai khoảng.

**Bẫy 4 — Mọi giờ đều cao điểm, không đổi dữ liệu gốc.** Kết quả là một khoảng phủ toàn bộ; list `counts` giữ nguyên.

**Bẫy 5 — Dữ liệu lớn.** 300.000 giờ, cửa sổ 50.000: xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python canh_bao_cao_diem.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
[10, 6, 4, 6, 17, 46, 90, 148, 203, 231, 221, 177, 139, 114, 117, 131, 154, 182, 220, 228, 187, 109]
[8, 9, 10, 18, 19] [(8, 12), (18, 21)]
Cao điểm (3 giờ, ngưỡng 200): 8h-12h, 18h-21h
Cao điểm (3 giờ, ngưỡng 150): 8h-13h, 16h-22h
Cao điểm (3 giờ, ngưỡng 500): không có | Cao điểm (24 giờ, ngưỡng 900): 0h-23h | Cửa sổ 25 giờ không hợp lệ | Cửa sổ 0 giờ không hợp lệ
[(0, 5), (7, 9)] [(0, 2), (4, 6)] []
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm trong trường hợp thường và trong từng bẫy.
- Thiết kế `window_sums` và `merge_alerts`: các bước (B1, B2, …), lưu đồ cho `merge_alerts`.
- Bảng chạy tay `merge_alerts([8, 9, 10, 18, 19], 3)`: mỗi dòng ghi cửa sổ đang xét, khoảng cuối cùng hiện có, quyết định gộp hay mở khoảng mới.
- Viết rõ điều kiện gộp dưới dạng một biểu thức so sánh và giải thích vì sao có "+ 1".
- Bảng Big-O thời gian của cách cộng lại từng cửa sổ và của cửa sổ trượt theo n và k; số phép cộng trừ của mỗi cách với n = 24, k = 3.
- Bộ dữ liệu thử: ít nhất 6 đầu vào phủ đủ 5 bẫy, ghi kết quả mong đợi và kết quả chạy thật.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `canh_bao_cao_diem.py`. Không đổi tên, tham số, chuỗi thông báo; không dùng `sum` trên lát cắt bên trong vòng lặp, không dùng `itertools`, NumPy.
- Xử lý đủ 5 bẫy; `python canh_bao_cao_diem.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 7 test có sẵn.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

Nhóm tài chính muốn dùng lại `window_sums` cho **doanh thu theo giờ tính bằng triệu đồng có phần lẻ** (số thực). Một bạn lo rằng cộng vào, trừ ra hàng trăm nghìn lần trên số thực sẽ làm kết quả lệch dần.

- Tìm hiểu vì sao `0.1 + 0.2` không bằng đúng `0.3` trong Python và `math.fsum` làm gì.
- Tạo `nghien_cuu.py`: sinh 200.000 giá trị số thực (có vài giờ doanh thu rất lớn xen giữa các giờ nhỏ), k = 24. So ba cách: trượt trực tiếp trên số thực; tính lại từng cửa sổ bằng `math.fsum` (coi là chuẩn); đổi sang đơn vị nguyên rồi trượt, cuối cùng mới chia. Ghi độ lệch lớn nhất so với chuẩn, độ lệch ở cửa sổ cuối, và thời gian (`timeit`, kèm phiên bản Python, máy đo).
- Kết luận gửi nhóm tài chính: có dùng được cửa sổ trượt trên số thực không, khi nào phải đổi sang số nguyên. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex20`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-20 rồi chép các tệp vào kho: `canh_bao_cao_diem.py`, `test_canh_bao_cao_diem.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `canh_bao_cao_diem.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
