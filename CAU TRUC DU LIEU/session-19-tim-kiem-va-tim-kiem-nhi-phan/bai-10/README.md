# Bảng điện tử chuyến xe trung chuyển ở kho tổng GHN

### 1. Bối cảnh & Vấn đề

![Tài xế nhìn bảng điện tử ở cửa kho để biết chuyến trung chuyển kế tiếp; lúc 07:00 thì chuyến 07:00 vẫn còn.](minh_hoa.png)

*Tài xế nhìn bảng điện tử ở cửa kho để biết chuyến trung chuyển kế tiếp; lúc 07:00 thì chuyến 07:00 vẫn còn.*

Bạn là kỹ sư phần mềm trong nhóm vận tải của Giao Hàng Nhanh (GHN).

Xe trung chuyển chạy từ **kho tổng Thủ Đức** tới các bưu cục theo giờ cố định. Giờ chạy trong ngày là list chuỗi `"HH:MM"` **đã xếp tăng dần**; có giờ hai xe cùng chạy (hai tuyến khác nhau), nên list có thể có giờ trùng. Ở cửa kho có **bảng điện tử** báo chuyến kế tiếp; tài xế xe tải và nhân viên kho tra giờ liên tục suốt ngày. Kho tổng ngày cao điểm có tới 50.000 lượt xe, bảng điện tử cập nhật hàng chục nghìn lần, nên nhóm dùng module `bisect` (Lesson 04) thay cho duyệt list.

Bản cũ của bảng điện tử duyệt list từ đầu mỗi lần cập nhật và dùng điều kiện "lớn hơn hẳn giờ hiện tại". Hậu quả là đúng 07:00, bảng đã chuyển sang chuyến 08:45 trong khi hai xe 07:00 còn đang xếp hàng; tài xế tưởng lỡ chuyến và đi vòng sang bưu cục khác. Ngày cao điểm, bảng còn chậm vài giây mỗi lần cập nhật vì phải duyệt hàng chục nghìn giờ chạy. Nhóm viết lại cả ba chức năng của bảng: dòng chuyến kế tiếp, danh sách vài chuyến sắp chạy cho màn hình phụ, và tra các chuyến trong một khung giờ cho bộ phận điều phối.

Quy ước: xe chạy **đúng** giờ ghi trên bảng, nên lúc 07:00 thì chuyến 07:00 **vẫn còn** (đang xếp hàng lên xe). Khung giờ tra cứu `[start, end]` **gồm cả hai đầu**.

### 2. Yêu cầu nghiệp vụ

**2.1. `next_departures(times, now, k)`**: list tối đa `k` giờ chạy đầu tiên từ `now` trở đi (gồm chuyến đúng `now`). `k` không dương trả list rỗng. Giờ `now` sai dạng (dùng `valid_time`, có sẵn) trả thông báo:

```plaintext
Giờ không hợp lệ: 7:00
```

**2.2. `board_line(times, now)`**: dòng bảng điện tử `Chuyến kế tiếp: 07:00`; không còn chuyến trả `Hết chuyến hôm nay`; giờ sai trả thông báo của 2.1.

**2.3. `departures_between(times, start, end)`**: list giờ chạy trong khung, gồm cả chuyến đúng `start` và đúng `end`. Giờ sai trả thông báo của 2.1 (kiểm tra `start` trước); `start > end` trả `Khung giờ không hợp lệ: 13:00 - 07:00`.

Mỗi hàm chỉ dùng `bisect_left`, `bisect_right` và lát cắt; không duyệt từng giờ. Lát cắt trả list mới nên list giờ gốc không bị sửa.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đúng giờ chạy.** Lúc `07:00`, chuyến kế tiếp là `07:00`, không phải `08:45`; lúc `21:00` vẫn còn chuyến `21:00`, lúc `21:01` thì hết chuyến.

**Bẫy 2 — Giờ trùng.** Hai chuyến 07:00 đều phải hiện trong `next_departures` và `departures_between`; khung `[07:00, 07:00]` trả hai chuyến.

**Bẫy 3 — Giờ và khung sai.** `"7:00"`, `"24:00"`, `"12:60"` sai dạng; khung ngược trả thông báo, không trả list rỗng.

**Bẫy 4 — Cuối ngày, k không dương, list rỗng.** Còn ít hơn `k` chuyến thì trả các chuyến còn lại; `k = 0` hoặc âm trả `[]`; list rỗng thì bảng báo hết chuyến.

**Bẫy 5 — Dữ liệu lớn, không sửa dữ liệu.** 50.000 giờ chạy, 10.000 lần cập nhật bảng xong trong **2 giây**; list giờ không bị sửa.

**Kịch bản chạy thử.** Chạy `python bang_xe_trung_chuyen.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
06:50 | Chuyến kế tiếp: 07:00
07:00 | Chuyến kế tiếp: 07:00
21:00 | Chuyến kế tiếp: 21:00
21:01 | Hết chuyến hôm nay
7:00 | Giờ không hợp lệ: 7:00
['07:00', '07:00', '08:45']
['21:00']
['07:00', '07:00', '08:45', '10:30', '13:00']
Khung giờ không hợp lệ: 13:00 - 07:00
Hết chuyến hôm nay
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Với mỗi hàm, chọn `bisect_left` hay `bisect_right` cho từng biên và giải thích bằng quy ước "đúng giờ vẫn còn" và "gồm cả hai đầu". Lập bảng kết quả hai hàm cho `"07:00"`, `"13:00"`, `"21:01"` trên list kịch bản.
- Thiết kế từng hàm theo bước (B1, B2, …), vẽ lưu đồ cho `departures_between`.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp theo n giờ chạy và k: thời gian của mỗi hàm; so với duyệt list.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `bang_xe_trung_chuyen.py`. Không đổi tên, tham số, thông báo; hàm ghi "Có sẵn" giữ nguyên; được thêm hàm phụ.
- Dùng `bisect_left`, `bisect_right`; không duyệt list giờ bằng vòng lặp; không sửa list vào.
- Xử lý đủ 5 bẫy ở mục 3; `python bang_xe_trung_chuyen.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở mỗi chỗ chọn `bisect_left` hay `bisect_right`.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex10`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-10 rồi chép các tệp vào kho: `bang_xe_trung_chuyen.py`, `test_bang_xe_trung_chuyen.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bang_xe_trung_chuyen.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
