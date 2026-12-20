# Chỉ số "chuyến vượt nhau" cho báo cáo chất lượng FUTA

### 1. Bối cảnh & Vấn đề

![Chuyến xuất bến trước lại đến nơi sau; nhóm chất lượng cần đếm số cặp chuyến vượt nhau cho hàng chục nghìn chuyến mỗi tháng.](minh_hoa.png)

*Chuyến xuất bến trước lại đến nơi sau; nhóm chất lượng cần đếm số cặp chuyến vượt nhau cho hàng chục nghìn chuyến mỗi tháng.*

Bạn là kỹ sư phần mềm trong nhóm chất lượng dịch vụ của FUTA Bus Lines (xe Phương Trang).

Trên tuyến TP.HCM – Đà Lạt, các chuyến xuất bến **theo thứ tự lịch**. Khách đặt chuyến sớm kỳ vọng đến nơi sớm hơn khách đi chuyến sau. Khi tắc đường hoặc dừng nghỉ quá lâu, một chuyến xuất bến trước lại **đến nơi muộn hơn** một chuyến xuất bến sau: hai chuyến **vượt nhau**, và khách của chuyến trước thường gọi tổng đài phàn nàn. Nhóm cần một chỉ số **"số cặp chuyến vượt nhau"** trong ngày để so giữa các tuyến và các tháng.

Đầu vào là list giờ đến nơi `"HH:MM"`, xếp **theo thứ tự xuất bến**. Một cặp chuyến (i, j) với i xuất bến trước j là **vượt nhau** khi giờ đến của i **muộn hơn hẳn** giờ đến của j; đến cùng giờ không tính. Ví dụ với sáu chuyến đến lúc 11:40, 12:05, 11:55, 12:30, 12:05, 11:50: chuyến thứ hai (12:05) vượt nhau với chuyến 11:55 và chuyến 11:50, tổng cả ngày là 6 cặp trên 15 cặp.

Báo cáo tháng gộp mọi tuyến, tới **20.000 chuyến**, và phải chạy xong trong vài giây. Nhóm cần **hai giải pháp khác nhau**, đo, so sánh, rồi chọn một giải pháp cho báo cáo. Không dùng `sort()`, `sorted()`.

### 2. Yêu cầu nghiệp vụ

**2.1. `count_overtakes_v1(arrivals)` và `count_overtakes_v2(arrivals)`**: trả số cặp chuyến vượt nhau. Hai hàm cho **cùng kết quả** trên mọi đầu vào nhưng **khác nhau về cách làm**; cả hai **không sửa** `arrivals`.

**2.2. `overtake_report(arrivals)`**: dòng báo cáo, dùng giải pháp bạn chọn. Kiểm tra theo thứ tự:

```plaintext
Không có chuyến
Không có cặp chuyến nào vượt nhau
Số cặp chuyến vượt nhau: 6 trên 15 cặp
```

Số cặp trong dòng cuối là n(n − 1)/2 với n chuyến.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đến cùng giờ.** Hai chuyến cùng đến 12:05 không vượt nhau: `["11:40", "12:05", "12:05", "13:00"]` cho 0.

**Bẫy 2 — Đảo ngược hoàn toàn.** Bốn chuyến đến 13:00, 12:00, 11:00, 10:00: mọi cặp đều vượt nhau, kết quả là 6.

**Bẫy 3 — Ít chuyến.** List rỗng in `Không có chuyến`; một chuyến in `Không có cặp chuyến nào vượt nhau`.

**Bẫy 4 — Không sửa dữ liệu.** Sau khi gọi bất kỳ hàm nào, list giờ đến giữ nguyên thứ tự xuất bến.

**Bẫy 5 — Báo cáo tháng.** 20.000 chuyến, `overtake_report` xong trong **2 giây**. Một trong hai giải pháp tự nhiên sẽ không đạt; đo để biết là giải pháp nào.

**Kịch bản chạy thử.** Chạy `python chuyen_vuot_nhau.py` phải in ra đúng (dòng đầu in thêm kết quả của hai giải pháp để đối chiếu):

```plaintext
6 6 | Số cặp chuyến vượt nhau: 6 trên 15 cặp
Không có cặp chuyến nào vượt nhau
Số cặp chuyến vượt nhau: 3 trên 3 cặp
Không có chuyến | Không có cặp chuyến nào vượt nhau
Dữ liệu gốc: ['11:40', '12:05', '11:55', '12:30', '12:05', '11:50']
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Đề xuất và phân tích nhiều giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của ba hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Đề xuất **ít nhất hai giải pháp** khác nhau, chỉ dùng kiến thức đã học. Với mỗi giải pháp: mô tả ý tưởng trong 2–3 câu, minh họa trên ví dụ ở mục 1, viết giải thuật từng bước (B1, B2, …). Gợi ý cho giải pháp thứ hai: khi trộn hai nửa đã xếp, mỗi lần lấy một phần tử bên phải, có bao nhiêu phần tử bên trái lớn hơn nó?
- Đếm số phép so sánh của hai giải pháp bằng công thức theo n, rồi kiểm chứng bằng một biến đếm với n = 1.000, 2.000, 4.000 (dữ liệu ngẫu nhiên, hạt giống cố định). Đo thêm thời gian bằng `timeit`; ghi phiên bản Python và máy đo.
- So sánh các giải pháp theo bảng 5 tiêu chí: thời gian (Big-O), bộ nhớ phụ (Big-O), kết quả đo, độ dễ đọc và dễ bảo trì, mức phù hợp với bối cảnh (báo cáo tháng 20.000 chuyến, kiểm tra nhanh một tuyến vài chục chuyến).
- Chọn giải pháp cho `overtake_report` và nêu lý do dựa trên bảng so sánh.

**(2) Chạy tay**

- Với mỗi giải pháp, chạy tay ví dụ sáu chuyến ở mục 1: giải pháp 1 ghi các cặp được đếm; giải pháp 2 ghi cây chia và số cặp đếm được ở mỗi lần trộn.

**(3) Triển khai code**

- Viết thân các hàm trong `chuyen_vuot_nhau.py`. Không đổi tên hàm, tham số, thông báo; được thêm hàm phụ.
- Hai hàm `_v1`, `_v2` cho cùng kết quả nhưng khác nhau về cách làm; `overtake_report` dùng giải pháp đã chọn.
- Không dùng `sort()`, `sorted()`.
- Xử lý đủ 5 bẫy; `python chuyen_vuot_nhau.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 8 test có sẵn (các test về giải pháp chạy trên cả hai hàm `_v1`, `_v2`).
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích nêu ý tưởng và độ phức tạp ở đầu mỗi hàm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex13`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-13 rồi chép các tệp vào kho: `chuyen_vuot_nhau.py`, `test_chuyen_vuot_nhau.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `chuyen_vuot_nhau.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
