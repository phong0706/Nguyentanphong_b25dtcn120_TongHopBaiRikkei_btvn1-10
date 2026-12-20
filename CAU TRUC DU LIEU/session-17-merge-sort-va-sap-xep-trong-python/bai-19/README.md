# Xếp vé theo lô trên máy bán vé ít bộ nhớ của FUTA

### 1. Bối cảnh & Vấn đề

![Máy bán vé chỉ xếp được vài nghìn vé một lần nhưng phải in bảng 200.000 vé theo giá; xếp từng lô rồi trộn.](minh_hoa.png)

*Máy bán vé chỉ xếp được vài nghìn vé một lần nhưng phải in bảng 200.000 vé theo giá; xếp từng lô rồi trộn.*

Bạn là kỹ sư phần mềm trong nhóm thiết bị của FUTA Bus Lines (xe Phương Trang), phụ trách trọn tính năng **xếp vé theo lô** trên máy bán vé ở bến.

Cuối ngày, máy bán vé phải in **bảng vé theo giá tăng dần** để đối soát tiền mặt; cùng giá thì giữ **thứ tự bán**. Mỗi vé là tuple `(mã vé, giá)`. Bến lớn bán tới 200.000 vé một ngày, nhưng máy bán vé đời cũ chỉ xếp được một **lô** tối đa vài nghìn vé một lần (bộ nhớ nhỏ); phần dữ liệu còn lại nằm trên thẻ nhớ. Đội thiết bị chọn cách làm của các hệ quản trị dữ liệu: **chia vé thành các lô liên tiếp, xếp từng lô, rồi trộn các lô đã xếp**, giống bước trộn của Merge sort (Lesson 01, 02). Trong bài này mọi thứ vẫn nằm trong list; số lô, số lần trộn và số vòng trộn là các con số đội thiết bị cần để ước lượng thời gian đọc ghi thẻ nhớ.

Xếp một lô được dùng `sorted` (Lesson 04, ổn định). Hàm `merge_by` (có sẵn) trộn hai lô.

### 2. Yêu cầu nghiệp vụ

**2.1. `split_batches(items, size)`**: chia vé thành các lô **liên tiếp**, mỗi lô tối đa `size` vé (lô cuối có thể ít hơn), mỗi lô đã xếp theo giá.

**2.2. `merge_batches(batches)`**: trộn các lô theo **vòng**: mỗi vòng trộn từng cặp lô **kề nhau**, lô lẻ cuối vòng chuyển sang vòng sau. Trả `(list mới, số lần gọi trộn, số vòng)`.

**2.3. `sort_tickets(tickets, size)`**: `size` phải là số nguyên dương; trả `(list vé đã xếp, dòng báo cáo)` hoặc thông báo lỗi:

```plaintext
Kích thước lô phải là số nguyên dương
Số lô: 5 | Lần trộn: 4 | Vòng trộn: 3
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng giá ở các lô khác nhau.** V02, V04, V08 cùng 250 nhưng nằm ở ba lô: kết quả vẫn V02, V04, V08 (thứ tự bán).

**Bẫy 2 — Số lô lẻ.** 9 vé, lô 2 vé: 5 lô, lô cuối 1 vé; không bỏ sót lô nào.

**Bẫy 3 — Lô ở biên.** Lô lớn hơn số vé: 1 lô, 0 lần trộn; lô 1 vé: 9 lô, 8 lần trộn, 4 vòng. Không có vé: `([], "Số lô: 0 | Lần trộn: 0 | Vòng trộn: 0")`.

**Bẫy 4 — Kích thước lô sai.** 0, số âm, số thực như 2.5: trả thông báo, không báo lỗi Python.

**Bẫy 5 — Bến lớn.** 200.000 vé, lô 5.000 vé: `Số lô: 40 | Lần trộn: 39 | Vòng trộn: 6`, xong trong 4 giây, kết quả đúng.

**Kịch bản chạy thử.** Chạy `python xep_theo_lo.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Số lô: 5 | Lần trộn: 4 | Vòng trộn: 3
V02, V04, V08, V07, V05, V01, V09, V03, V06
Số lô: 1 | Lần trộn: 0 | Vòng trộn: 0 | Số lô: 9 | Lần trộn: 8 | Vòng trộn: 4
([], 'Số lô: 0 | Lần trộn: 0 | Vòng trộn: 0') | Kích thước lô phải là số nguyên dương
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của ba hàm, trong trường hợp thường và trong từng bẫy.
- Giải thuật `merge_batches` từng bước và lưu đồ. Chứng minh số lần trộn luôn bằng số lô trừ 1, và số vòng bằng số lần chia đôi số lô tới 1 (làm tròn lên). Kiểm tra với 5, 9, 40 lô.
- Giải thích vì sao kết quả giữ thứ tự bán khi cùng giá (gắn với `sorted` ổn định và quy tắc lấy bên trái của `merge_by`). Nếu trộn lô 1 với lô 3 trước thì sao?
- Chạy tay kịch bản lô 2 vé: các lô sau khi xếp, rồi list sau từng vòng.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp theo n vé và kích thước lô s: thời gian xếp các lô, thời gian trộn (mỗi vòng chép bao nhiêu vé), bộ nhớ phụ.

**(2) Triển khai code**

- Viết thân các hàm trong `xep_theo_lo.py`. Không đổi tên, tham số, thông báo; giữ nguyên `merge_by`; được thêm hàm phụ.
- Chỉ dùng `sorted` để xếp **từng lô**; không xếp lại toàn bộ list; không sửa list vé vào.
- Xử lý đủ 5 bẫy; `python xep_theo_lo.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ đếm lần trộn và vòng.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu thuật toán **Timsort** mà `sorted` của Python dùng: "đoạn đã xếp" (run) là gì, Timsort tận dụng chúng ra sao, và nó liên quan gì tới bước trộn bạn vừa viết.
- Tạo `nghien_cuu.py`: đo `sorted` trên 200.000 số trong ba trường hợp: xáo trộn, đã xếp, và 40 đoạn đã xếp nối nhau (giống đầu ra của bước xếp lô). Giải thích kết quả đo.
- Tìm hiểu "external sorting" trong các hệ quản trị cơ sở dữ liệu: điểm giống và khác với bài này. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex19`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-19 rồi chép các tệp vào kho: `xep_theo_lo.py`, `test_xep_theo_lo.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `xep_theo_lo.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
