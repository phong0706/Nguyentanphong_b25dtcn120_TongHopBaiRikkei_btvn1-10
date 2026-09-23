 Báo Cáo Phân Tích & Thiết Kế Phân Hệ Tính Cước GrabRide

 1. Phân tích Bài toán (Input / Output)

Đầu vào (Input)
- `vehicle_type` (`int`): Mã loại dịch vụ (1: GrabBike, 2: GrabCar).
- `distance` (`double`): Quảng đường di chuyển (km).
- `is_peak_or_rain` (`int`): Trạng thái thời tiết/giờ cao điểm (1: Có phụ phí, 0: Không phụ phí).

# Đầu ra (Output)
- Thông báo lỗi chi tiết nếu dữ liệu nhập vào không hợp lệ và hủy hóa đơn.
- Hóa đơn chi tiết hiển thị: Cước phí cơ sở (Base Fare), Phụ phí biến đổi (Dynamic Surcharge), và Tổng tiền thanh toán (Total Fare) định dạng kiểu số nguyên (VND).

---

 2. Đề xuất Giải pháp Logic

1. **Tầng Kiểm soát Dữ liệu Đầu vào (Validation Layer):**
    - Lỗi cự ly: Kiểm tra `distance <= 0.0` hoặc `distance > 300.0`.
    - Lỗi mã xe & trạng thái: Kiểm tra `vehicle_type != 1 && vehicle_type != 2` hoặc `is_peak_or_rain != 0 && is_peak_or_rain != 1`.
    - Nếu vi phạm bất kỳ điều kiện nào, in thông báo lỗi và kết thúc chương trình sớm (`return 0` / `return 1`).

2. **Tầng Tính Cước Cơ Sở (Base Fare Calculation):**
    - Áp dụng cấu trúc `if - else if`:
        - Nếu `vehicle_type == 1` (GrabBike):
            - `distance <= 2.0`: `base_fare = 12000.0`
            - `distance > 2.0`: `base_fare = 12000.0 + (distance - 2.0) * 4500.0`
        - Nếu `vehicle_type == 2` (GrabCar):
            - `distance <= 2.0`: `base_fare = 25000.0`
            - `distance > 2.0`: `base_fare = 25000.0 + (distance - 2.0) * 10000.0`

3. **Tầng Tính Phụ Phí Biến Đổi & Tổng Cước (Surcharge & Total Fare):**
    - Nếu `is_peak_or_rain == 1`: `surcharge = base_fare * 0.2` (tương đương hệ số 1.2x).
    - Nếu `is_peak_or_rain == 0`: `surcharge = 0.0`.
    - `total_fare = base_fare + surcharge`.

---

## 3. Thiết kế Các Bước Xử lý (Pseudocode)

```text
BƯỚC 1: Nhập vehicle_type, distance, is_peak_or_rain từ bàn phím.

BƯỚC 2: Kiểm tra dữ liệu hợp lệ:
    NẾU (distance <= 0.0 TRẮC NGHIỆM HOẶC distance > 300.0) THÌ
        In "Lỗi: Quang duong khong hop le (phai > 0 va <= 300km)!"
        Dừng chương trình.
    NẾU (vehicle_type != 1 VÀ vehicle_type != 2) THÌ
        In "Lỗi: Ma loai xe khong hop le!"
        Dừng chương trình.
    NẾU (is_peak_or_rain != 0 VÀ is_peak_or_rain != 1) THÌ
        In "Lỗi: Trang thai phu phi khong hop le!"
        Dừng chương trình.

BƯỚC 3: Tính cước cơ sở (base_fare):
    NẾU vehicle_type == 1 THÌ
        NẾU distance <= 2.0 THÌ base_fare = 12000
        NGƯỢC LẠI THÌ base_fare = 12000 + (distance - 2.0) * 4500
    NGƯỢC LẠI NẾU vehicle_type == 2 THÌ
        NẾU distance <= 2.0 THÌ base_fare = 25000
        NGƯỢC LẠI THÌ base_fare = 25000 + (distance - 2.0) * 10000

BƯỚC 4: Tính phụ phí (surcharge) và tổng tiền (total_fare):
    NẾU is_peak_or_rain == 1 THÌ surcharge = base_fare * 0.2
    NGƯỢC LẠI THÌ surcharge = 0
    total_fare = base_fare + surcharge

BƯỚC 5: Hiển thị hóa đơn chi tiết ra màn hình.