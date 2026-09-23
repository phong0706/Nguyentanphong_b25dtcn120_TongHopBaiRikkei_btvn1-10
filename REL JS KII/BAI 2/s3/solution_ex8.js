// Gói logic vào hàm để dễ dàng chạy thử 4 bộ test case
function calculateGrabFare(memberTier, distanceInKm, isPeakHour) {
  // 1. Tính cước di chuyển cơ sở
  let baseFare = 0;
  if (distanceInKm <= 2) {
    baseFare = 12000;
  } else {
    baseFare = 12000 + (distanceInKm - 2) * 4500;
  }

  // 2. Áp dụng phụ phí vận hành (cao điểm)
  let totalFare = baseFare;
  if (isPeakHour) {
    totalFare = totalFare * 1.2;
  }

  // 3. Phân loại hạng hội viên bằng switch-case
  let discountRate = 0;
  let maxDiscount = 0;

  switch (memberTier) {
    case "PLATINUM":
      discountRate = 0.15; // Giảm 15%
      maxDiscount = 30000;
      break;
    case "GOLD":
      discountRate = 0.10; // Giảm 10%
      maxDiscount = 20000;
      break;
    case "SILVER":
      discountRate = 0.05; // Giảm 5%
      maxDiscount = 10000;
      break;
    case "STANDARD":
    default:
      discountRate = 0;
      maxDiscount = 0;
      break;
  }

  // 4. Tính toán mức giảm giá và áp dụng chặn trần (Toán tử 3 ngôi)
  let calculatedDiscount = totalFare * discountRate;
  let finalDiscount = (calculatedDiscount > maxDiscount) ? maxDiscount : calculatedDiscount;

  // 5. Tính cước thanh toán và áp dụng cước sàn bảo trợ (Toán tử 3 ngôi)
  let finalPay = totalFare - finalDiscount;
  finalPay = (finalPay < 12000) ? 12000 : finalPay;

  // In hóa đơn ra màn hình
  console.log(`\n--- HÓA ĐƠN HẠNG ${memberTier} ---`);
  console.log(`Quãng đường: ${distanceInKm} km | Cao điểm: ${isPeakHour ? "Có" : "Không"}`);
  console.log(`Cước ban đầu (đã gồm phụ phí): ${totalFare.toLocaleString('vi-VN')} VNĐ`);
  console.log(`Mức giảm giá hội viên: ${finalDiscount.toLocaleString('vi-VN')} VNĐ`);
  console.log(`Cước thanh toán cuối cùng: ${finalPay.toLocaleString('vi-VN')} VNĐ`);
  console.log("---------------------------------");
}

/** 
 * THỰC THI 4 BỘ DỮ LIỆU KIỂM THỬ (TEST CASES)
 */
// Case 1: Platinum đi xa, có giờ cao điểm (bị chặn trần giảm giá)
calculateGrabFare("PLATINUM", 15, true); 

// Case 2: Gold đi vừa phải, không giờ cao điểm
calculateGrabFare("GOLD", 8, false); 

// Case 3: Silver đi gần, có giờ cao điểm
calculateGrabFare("SILVER", 2, true); 

// Case 4: Standard đi rất ngắn, có mã giảm cũng không được giảm dưới 12k (cước sàn)
calculateGrabFare("STANDARD", 1, false);