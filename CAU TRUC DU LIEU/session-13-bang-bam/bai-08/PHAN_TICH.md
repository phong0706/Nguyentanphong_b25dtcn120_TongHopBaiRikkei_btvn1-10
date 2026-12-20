# Phân tích lỗi QuoteCache

## 1. Chạy tay bốn lần hỏi đầu (mã hiện tại)

Mã hiện tại dùng `key = int(distance_km)`, nên khóa chỉ là số km nguyên và không có loại xe.

| Lần | Lệnh | Khóa | Gọi dịch vụ? | Trả về | `_cache` sau lệnh |
|---|---|---|---|---|---|
| 1 | quote(5.2, "Bike") | 5 | Có | 35400 | {5: 35400} |
| 2 | quote(5.2, "Car") | 5 | Không | 35400 | {5: 35400} |
| 3 | quote(5.8, "Bike") | 5 | Không | 35400 | {5: 35400} |
| 4 | quote(5.24, "Bike") | 5 | Không | 35400 | {5: 35400} |

## 2. Vì sao Car 5,2 km trả giá Bike

Khóa chỉ chứa quãng đường, thiếu loại xe. Hai yêu cầu cùng quãng đường nhưng khác xe đều ra cùng một khóa, nên Car nhận giá Bike. Cùng lý do, 5,8 km (khóa 5) nhận giá của 5,2 km.

List `[quãng đường, loại xe]` không làm khóa được vì list có thể thay đổi, nên dict từ chối với `TypeError: unhashable type: 'list'`. Tuple `(5.2, "Car")` là bất biến và băm được, nên dùng tuple.

## 3. int(distance_km) và round(distance_km, 1)

| Quãng đường | int() | round(…, 1) |
|---|---|---|
| 5,2 | 5 | 5,2 |
| 5,24 | 5 | 5,2 |
| 5,8 | 5 | 5,8 |
| 5,25 | 5 | 5,2 |

`int()` cắt bỏ phần thập phân nên 5,2, 5,24, 5,8 và 5,25 đều thành khóa 5. Đặc tả yêu cầu làm tròn tới 0,1 km, nên dùng `round(…, 1)`. Với cách này 5,2 và 5,24 trùng khóa (5,2), còn 5,8 là khóa riêng. Ghi chú: 5,25 làm tròn ra 5,2 vì Python làm tròn về số chẵn khi đứng giữa hai giá trị, và 5,25 biểu diễn nhị phân đúng là 5,25.

## 4. Gọi dịch vụ với quãng đường gốc thay vì đã làm tròn

Nếu gọi `price` với quãng đường gốc, giá lưu theo khóa phụ thuộc vào người hỏi đầu tiên. Ví dụ với Bike, khóa (5,2, "Bike"):

- Hỏi 5,24 trước: `price(5.24)` = 13000 + 4300 × 5,24 = 35532, làm tròn 35500. Lưu 35500. Sau đó hỏi 5,22 nhận 35500.
- Hỏi 5,22 trước: `price(5.22)` = 35446, làm tròn 35400. Lưu 35400. Sau đó hỏi 5,24 nhận 35400.

Cùng một khóa nhưng giá khác nhau tùy thứ tự. Gọi với quãng đường đã làm tròn (5,2) thì kết quả luôn là 35400, không phụ thuộc thứ tự.

## 5. Vì sao self._cache.clear không xóa gì

`self._cache.clear` không có dấu ngoặc, nên Python chỉ lấy ra phương thức (đối tượng hàm) rồi bỏ đi. Đây là một biểu thức, không phải lệnh gọi, nên không có lỗi. Kiểm tra: `f = d.clear` không xóa `d`, còn `f()` mới xóa. Sửa thành `self._cache.clear()`.

## 6. Số lần gọi dịch vụ sau khi sửa

Sau khi sửa kịch bản gọi dịch vụ 3 lần: Bike 5,2, Car 5,2, Bike 5,8. Hỏi Bike 5,24 trúng khóa (5,2, Bike) nên không gọi. Vòng 1000 lần Car 5,2 đều trúng cache.

Không có bộ nhớ đệm: 4 lần hỏi đầu cộng 1000 lần hỏi Car là 1004 lần gọi. Tiết kiệm 1001 lần gọi. Với 300 ms mỗi lần, tiết kiệm khoảng 1001 × 0,3 = 300,3 giây, khoảng 5 phút cho riêng kịch bản này.

## 7. Năm bộ dữ liệu thử

| Bộ dữ liệu | Kết quả mong đợi |
|---|---|
| Cùng 5,2 km, hai loại xe (Bike, Car) | Bike 35400, Car 90700; 2 lần gọi; 2 khóa |
| 5,22 km và 5,24 km (Bike) | Cả hai 35400; 1 lần gọi (cùng khóa 5,2) |
| Hỏi Car 5,2, đổi surge 1,5, reset(), hỏi lại | Lần sau 136100; tổng 2 lần gọi; 1 khóa |
| Hỏi Car 5,2, đổi surge 1,5, không reset() | Vẫn 90700 (giá cũ); 1 lần gọi; đây là hành vi đúng theo đặc tả, reset là trách nhiệm của nhóm gọi |
| 1000 lần hỏi Car 5,2 | 1 lần gọi; 1 khóa |

## 8. Kích thước bộ nhớ đệm

Quãng đường từ 0,1 đến 50 km có 500 giá trị (0,1; 0,2; …; 50,0). Với 2 loại xe, số khóa tối đa là 500 × 2 = **1000**. Mỗi khóa là một tuple nhỏ và một số nguyên, nên bộ nhớ không đáng kể. Bộ nhớ đệm không tăng mãi vì số khóa bị chặn bởi số giá trị làm tròn.

Không đáng dùng bộ nhớ đệm khi: quãng đường hầu như không lặp lại (ví dụ tọa độ liên tục không làm tròn), số lần hỏi cùng khóa thấp, hoặc hệ số surge đổi thường xuyên đến mức phải reset liên tục (khi đó giá đã lưu hầu như không được dùng lại). Khi surge đổi thường xuyên, cần cân nhắc khóa có chứa hệ số surge thay vì reset thủ công, để tránh quên gọi reset.