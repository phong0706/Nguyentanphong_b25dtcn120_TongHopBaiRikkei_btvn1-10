# Tính cước theo vùng và khối lượng cho hóa đơn shop của GHN

### 1. Bối cảnh & Vấn đề

![Mỗi tối hệ thống tính cước cho cả trăm nghìn đơn; bảng cước sửa tay từng bị gõ trùng ngưỡng.](minh_hoa.png)

*Mỗi tối hệ thống tính cước cho cả trăm nghìn đơn; bảng cước sửa tay từng bị gõ trùng ngưỡng.*

Bạn là kỹ sư phần mềm trong nhóm tính cước của Giao Hàng Nhanh (GHN).

Cước giao hàng phụ thuộc **vùng** (nội thành, ngoại thành, liên tỉnh) và **khối lượng** kiện. Mỗi vùng có một bảng cước riêng, lưu trong dict `TABLES` (có sẵn): tên vùng → `(ngưỡng, cước)`, với `ngưỡng` là list gam tăng dần và `cước` nhiều hơn `ngưỡng` một mức (mức cuối cho kiện vượt ngưỡng lớn nhất). Chữ **"đến"** trong bảng công bố gồm cả ngưỡng: nội thành "đến 500 g: 22.000 đồng" nghĩa là kiện đúng 500 g tính 22.000 đồng.

Bộ phận kinh doanh sửa bảng cước vài lần mỗi năm bằng tay. Đã có lần một ngưỡng bị gõ trùng (`[500, 500, 2000]`), tra bằng `bisect` vẫn ra số nhưng sai mức, và hàng nghìn đơn bị tính sai trước khi có người phát hiện. Vì vậy hàm tính cước phải **kiểm tra bảng** trước khi tra, và **từ chối** bảng lỗi bằng một thông báo rõ ràng.

Mỗi tối, hệ thống tính cước cho toàn bộ đơn trong ngày (tới 100.000 đơn) để xuất hóa đơn cho shop. Nhóm dùng `bisect` (Lesson 04) để tra mức thay cho chuỗi `if … elif` dài khác nhau ở từng vùng.

### 2. Yêu cầu nghiệp vụ

**2.1. `table_error(limits, fees)`**: `None` nếu bảng hợp lệ; ngược lại trả lý do, kiểm tra theo thứ tự: số mức cước không bằng số ngưỡng cộng một trả `số mức cước phải nhiều hơn số ngưỡng một`; có ngưỡng không dương hoặc không tăng ngặt trả `ngưỡng phải dương và tăng dần`.

**2.2. `quote(zone, weight, tables)`**: cước (số nguyên) của một kiện. Tên vùng qua `normalize` (có sẵn). Kiểm tra theo thứ tự và trả đúng từng chữ:

```plaintext
Vùng không hợp lệ: hải đảo
Khối lượng không hợp lệ: 0
Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần
```

**2.3. `quote_many(orders, tables)`**: `orders` là list `(mã đơn, vùng, gam)`. Mỗi đơn một dòng `GH101 | nội thành | 500 g | 22000` (vùng đã chuẩn hóa); đơn lỗi in `GH105 | lỗi: <thông báo của 2.2>` và **không** cộng vào tổng. Dòng cuối `Tổng cước: <tổng>`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đúng ngưỡng.** Ở mọi vùng, kiện đúng bằng một ngưỡng tính mức của ngưỡng đó; kiện ngưỡng cộng 1 gam tính mức trên.

**Bẫy 2 — Tên vùng khác kiểu và vùng lạ.** `" ngoại thành "`, `"LIÊN TỈNH"` hợp lệ; `"hải đảo"` trả thông báo vùng.

**Bẫy 3 — Bảng lỗi.** Ngưỡng trùng, ngưỡng không dương, thiếu hoặc thừa mức cước đều bị từ chối với lý do đúng; không bao giờ trả một con số từ bảng lỗi.

**Bẫy 4 — Khối lượng không dương, list đơn rỗng.** Khối lượng 0 hoặc âm trả thông báo; list đơn rỗng chỉ có dòng `Tổng cước: 0`. Không sửa `tables`.

**Bẫy 5 — Dữ liệu lớn.** 100.000 đơn, ba vùng: xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python bang_cuoc_vung.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
GH101 | nội thành | 500 g | 22000
GH102 | ngoại thành | 3000 g | 42000
GH103 | liên tỉnh | 3001 g | 68000
GH104 | liên tỉnh | 120 g | 32000
GH105 | lỗi: Vùng không hợp lệ: hải đảo
GH106 | lỗi: Khối lượng không hợp lệ: 0
Tổng cước: 164000
Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần
Bảng cước lỗi (nội thành): số mức cước phải nhiều hơn số ngưỡng một
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Giải thích chọn `bisect_left` hay `bisect_right` theo quy tắc "đến" gồm cả ngưỡng; lập bảng hai hàm cho 500, 501, 3000, 3001 gam ở vùng liên tỉnh.
- Chạy tay `bisect_left` trên bảng lỗi `[500, 500, 2000]` với 500 gam và 700 gam: vì sao tra vẫn ra số mà sai ý nghĩa?
- Thiết kế `quote` theo bước (B1, B2, …) và lưu đồ, đúng thứ tự kiểm tra.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp theo m đơn và k ngưỡng mỗi bảng. Kiểm tra bảng trong mỗi lần `quote` có làm chậm không? Đề xuất cách kiểm tra mỗi bảng một lần.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `bang_cuoc_vung.py`. Không đổi tên, tham số, thông báo; `TABLES` và hàm ghi "Có sẵn" giữ nguyên; được thêm hàm phụ.
- Tra mức bằng `bisect`; không dùng chuỗi `if … elif` theo khối lượng; không sửa `tables`.
- Xử lý đủ 5 bẫy ở mục 3; `python bang_cuoc_vung.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ chọn hàm `bisect` và chỗ kiểm tra bảng.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex11`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-11 rồi chép các tệp vào kho: `bang_cuoc_vung.py`, `test_bang_cuoc_vung.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bang_cuoc_vung.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
