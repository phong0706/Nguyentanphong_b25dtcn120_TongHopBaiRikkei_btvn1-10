/**
 * NGUYÊN NHÂN GỐC RỄ (ROOT CAUSE):
 * Lỗi ở nhánh else tính sai quãng đường phụ trội. 
 * Thay vì chỉ nhân số km vượt mức 2km đầu, đoạn mã cũ lấy toàn bộ distanceKm nhân với pricePerAdditionalKm.
 * Sửa lại thành: (distanceKm - 2) * pricePerAdditionalKm
 * 
 * BẢNG TEST CASES ĐỐI CHỨNG
 * | Trường hợp kiểm thử            | Dữ liệu đầu vào                         | Kết quả sai thực tế | Kết quả đúng mong đợi |
 * |--------------------------------|-----------------------------------------|---------------------|-----------------------|
 * | Khoảng cách <= 2km, không mưa  | distanceKm = 2, isRaining = false       | 12000               | 12000                 |
 * | Khoảng cách > 2km, trời mưa    | distanceKm = 4, isRaining = true        | 36000               | 25200                 |
 */

// Module tính cước chuyến đi GrabRide
const distanceKm = 4;
const isRaining = true; // Đổi thành true để test trường hợp mưa theo Test Case 2

const baseFare = 12000;
const pricePerAdditionalKm = 4500;
const weatherMultiplier = 1.2;

let totalFare = 0;

if (distanceKm <= 2) {
  totalFare = baseFare;
} else {
  //khắc phục lỗi: Trừ đi 2km đầu tiên 
  totalFare = baseFare + (distanceKm - 2) * pricePerAdditionalKm;
}

if (isRaining) {
  totalFare = totalFare * weatherMultiplier;
}

console.log('Khoảng cách di chuyển:', distanceKm, 'km');
console.log('Tổng cước phí chuyến đi:', totalFare, 'VNĐ');