# Phân hệ Quyết toán Đơn hàng Đa tầng ShopeeFood

## 1. Ý tưởng thiết kế và giải pháp kỹ thuật

Hệ thống được thiết kế hoàn toàn bằng việc kết hợp các biểu thức logic (`&&`, `||`, `!`), toán tử quan hệ (`>=`, `<=`, `===`) và ép kiểu ngầm định (Implicit Type Conversion) để xử lý toàn bộ luồng nghiệp vụ mà **không cần sử dụng cấu trúc rẽ nhánh (`if-else`, `switch-case`) hay vòng lặp**.

### A. Ép kiểu ngầm định Boolean sang Number trong tính toán
JavaScript tự động chuyển đổi giá trị `true` thành `1` và `false` thành `0` khi tham gia vào các phép tính số học:
* **Phụ phí cao điểm:**  
  `const peakSurcharge = isPeakHour * 10000;`  
  Nếu `isPeakHour` nhận giá trị `true` (1), kết quả là `10.000`. Ngược lại `false` (0) cho kết quả là `0`.
* **Giảm giá Freeship:**  
  `const shippingDiscount = isFreeshipEligible * 15000;`  
  Tương tự, tiền giảm giá chỉ phát sinh `15.000` khi `isFreeshipEligible` đạt điều kiện `true`.

### B. Logic ngắn mạch (Short-circuit Evaluation) trong thẩm định đơn
Sử dụng toán tử `&&` để tạo chuỗi điều kiện thẩm định an toàn:
* **Kiểm tra NaN:** Sử dụng `!Number.isNaN()` cho 4 biến đầu vào nhằm chặn trường hợp chuỗi thô chứa ký tự không hợp lệ khi ép kiểu bằng `Number()`.
* **Quyết toán về 0 VNĐ:**  
  `const finalPayment = isOrderValid && calculatedPayment;`  
  Nếu `isOrderValid` bằng `false`, toán tử `&&` trả về ngay lập tức giá trị `false` (tương đương `0` trong hiển thị số tiền thanh toán khi quyết toán), loại bỏ toàn bộ tổng tiền đã tính toán trước đó.

### C. Công thức tính cước phí bậc thang không dùng rẽ nhánh
* Để tính 1km đầu giá 16.000 VNĐ và mỗi km tiếp theo giá 4.000 VNĐ, công thức áp dụng là:  
  `16000 + Math.max(0, distance - 1) * 4000`  
  Hàm `Math.max(0, distance - 1)` đảm bảo khoảng cách dưới 1km không sinh ra giá trị âm (tránh trường hợp trừ ngược phí).

---

## 2. Bảng Test Cases kiểm thử điều kiện biên

| Mã TC | Ngữ cảnh kiểm thử | Dữ liệu đầu vào | Trạng thái mong đợi | Số tiền thanh toán |
| :--- | :--- | :--- | :--- | :--- |
| **TC01** | Đơn hàng chuẩn hợp lệ (Giờ cao điểm trưa + Freeship) | `rawPrice: "45000"`, `rawQuantity: "3"`, `rawDistance: "4.5"`, `rawHour: "12"`, `voucherCode: "FREESHIP_EXTRA"`, `stock: 10`, `isOpen: true` | HỢP LỆ | `160.000` VNĐ |
| **TC02** | Số lượng vượt quá tồn kho | `rawQuantity: "15"`, `stock: 10` (các tham số khác hợp lệ) | KHÔNG HỢP LỆ | `0` VNĐ |
| **TC03** | Khoảng cách vượt quá giới hạn (16km > 15km) | `rawDistance: "16"` (các tham số khác hợp lệ) | KHÔNG HỢP LỆ | `0` VNĐ |
| **TC04** | Dữ liệu đầu vào chứa ký tự không hợp lệ (`NaN`) | `rawPrice: "45000abc"` | KHÔNG HỢP LỆ | `0` VNĐ |
| **TC05** | Quán đóng cửa | `isOpen: false` | KHÔNG HỢP LỆ | `0` VNĐ |