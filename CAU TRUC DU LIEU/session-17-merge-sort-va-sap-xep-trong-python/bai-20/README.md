# Bảng xếp hạng tài xế FUTA nhận điểm theo lô

### 1. Bối cảnh & Vấn đề

![Điểm hài lòng của tài xế đến theo lô vài trăm người; bảng 50.000 tài xế phải luôn đúng hạng mà không xếp lại cả bảng.](minh_hoa.png)

*Điểm hài lòng của tài xế đến theo lô vài trăm người; bảng 50.000 tài xế phải luôn đúng hạng mà không xếp lại cả bảng.*

Bạn là kỹ sư phần mềm trong nhóm nhân sự vận hành của FUTA Bus Lines (xe Phương Trang), phụ trách trọn tính năng **bảng xếp hạng tài xế theo điểm hài lòng**.

Toàn mạng có khoảng 50.000 tài xế. Điểm hài lòng (0 đến 5) của tài xế được tính lại khi khách chấm sao, nhưng hệ thống chấm điểm gửi sang **theo lô**: mỗi vài phút một lô vài trăm cặp `(mã tài xế, điểm mới)`. Bảng xếp hạng phải **luôn đúng thứ tự** để ứng dụng hiện "Top tài xế" và trả lời "Tôi đứng thứ mấy?". Quy tắc: **điểm cao trước; cùng điểm thì mã nhỏ trước**. Hàm `before` (có sẵn) so hai cặp theo quy tắc này.

Xếp lại cả 50.000 tài xế sau mỗi lô là quá phí, vì chỉ vài trăm người đổi điểm. Ý tưởng của nhóm: **bỏ các tài xế trong lô ra khỏi bảng, xếp riêng lô nhỏ, rồi trộn lô vào bảng** (Lesson 01): bảng còn lại vẫn đã xếp, lô vừa xếp cũng đã xếp. Mã tài xế trong bài là mã giả định.

### 2. Yêu cầu nghiệp vụ

**2.1. `apply_batch(updates)`**: nhận một lô. Điểm ngoài 0–5 bị bỏ qua; **mã lặp trong cùng một lô lấy điểm cuối cùng**; mã chưa có là tài xế mới. Trả list dòng: dòng tóm tắt (số tài xế hợp lệ khác nhau trong lô, số tài xế mới), rồi các dòng bỏ qua theo thứ tự trong lô:

```plaintext
Đã cập nhật 3 tài xế (mới: 1)
Bỏ qua TX309: điểm 5.2
```

**2.2. `top(k)`**: k dòng đầu bảng dạng `1. TX221 4.95`; `k <= 0` trả về `[]`.

**2.3. `rank_of(code)`**: `TX117 đứng thứ 5/5` (hạng/số tài xế), hoặc `Không có tài xế TX999`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Mã lặp trong lô.** TX150 có 4.8 rồi 4.85 trong cùng lô: bảng chỉ có một TX150, điểm 4.85, đếm là một tài xế mới.

**Bẫy 2 — Điểm sai trong lô.** TX309 gửi 5.2: dòng bỏ qua, TX309 giữ điểm cũ và hạng cũ tương ứng.

**Bẫy 3 — Lên hạng, xuống hạng.** TX221 từ cuối lên đầu, TX117 từ đầu xuống cuối: mỗi tài xế xuất hiện **đúng một lần**; cập nhật cùng một tài xế nhiều lô liên tiếp không làm bảng dài thêm.

**Bẫy 4 — Bảng rỗng, lô rỗng, k biên.** Bảng mới chưa có ai: `top(3)` là `[]`; lô rỗng trả `Đã cập nhật 0 tài xế (mới: 0)`.

**Bẫy 5 — Toàn mạng.** Bảng 50.000 tài xế, rồi 100 lô × 500 cập nhật: xong trong **4 giây**, bảng đúng thứ tự.

**Kịch bản chạy thử.** Chạy `python bang_diem_tai_xe.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
['Đã cập nhật 4 tài xế (mới: 4)']
['Đã cập nhật 3 tài xế (mới: 1)', 'Bỏ qua TX309: điểm 5.2']
1. TX221 4.95
2. TX150 4.85
3. TX204 4.8
TX117 đứng thứ 5/5 | Không có tài xế TX999 | []
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của ba phương thức, trong trường hợp thường và trong từng bẫy.
- Thiết kế dữ liệu: lưu những gì để vừa giữ bảng đã xếp, vừa biết nhanh một mã đã có hay chưa.
- Giải thuật `apply_batch` từng bước (B1, B2, …) và lưu đồ; vì sao phải bỏ tài xế khỏi bảng trước khi trộn lô vào.
- Chạy tay hai lô của kịch bản: bảng sau khi bỏ, lô sau khi xếp, bảng sau khi trộn.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp của `apply_batch` theo n tài xế và b cập nhật trong lô; so với xếp lại cả bảng sau mỗi lô.

**(2) Triển khai code**

- Viết thân các phương thức trong `bang_diem_tai_xe.py`. Không đổi tên, tham số, thông báo; `before` giữ nguyên; được thêm thuộc tính và hàm phụ.
- Được dùng `sorted` cho **lô**; không xếp lại cả bảng (không `sort()`, `sorted()` trên bảng).
- Xử lý đủ 5 bẫy; `python bang_diem_tai_xe.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở các bước của `apply_batch`.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu mô-đun `bisect` (`bisect_left`, `insort`) của thư viện chuẩn Python: nó tìm vị trí chèn trong list đã xếp thế nào? (Ý tưởng **tìm kiếm nhị phân** sẽ học ở Session 19; ở đây chỉ cần hiểu ở mức dùng.)
- Tạo `nghien_cuu.py`: cài cách thứ hai cho bảng xếp hạng dùng `bisect` để chèn từng tài xế của lô; kiểm tra cùng kết quả `top(5)` với cách trộn cả lô trên dữ liệu của bẫy 5 (20 lô là đủ); đo hai cách bằng `timeit`.
- Giải thích số đo: chèn một phần tử vào list Python tốn bao nhiêu bước dù tìm vị trí rất nhanh? Khi nào chèn từng người tốt hơn trộn cả lô? Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex20`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-20 rồi chép các tệp vào kho: `bang_diem_tai_xe.py`, `test_bang_diem_tai_xe.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bang_diem_tai_xe.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
