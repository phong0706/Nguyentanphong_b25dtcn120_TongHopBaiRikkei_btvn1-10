const partyHost = "Nguyễn Tấn Phong";
const venueCost = 1500000;
const foodCostPerGuest = 250000;
const guestCount = 8;
const drinkCost = 800000;
const decorCost = 500000;
const targetBudget = 5000000;

const foodTotal = foodCostPerGuest * guestCount;
const totalPartyCost = venueCost + foodTotal + drinkCost + decorCost;
const costPerGuest = totalPartyCost / guestCount;
const budgetVariance = targetBudget - totalPartyCost;

const budgetReport = `
=====================================================
          BẢNG DỰ TOÁN NGÂN SÁCH TIỆC SINH NHẬT       
=====================================================
Chủ trì bữa tiệc : ${partyHost}
Số lượng khách   : ${guestCount} người
-----------------------------------------------------
CHI TIẾT CÁC KHOẢN CHI PHÍ (VNĐ):
- Phí thuê địa điểm       : ${venueCost.toLocaleString("vi-VN")} VNĐ
- Đơn giá suất ăn/khách   : ${foodCostPerGuest.toLocaleString("vi-VN")} VNĐ
- Tổng tiền đồ ăn         : ${foodTotal.toLocaleString("vi-VN")} VNĐ
- Phí đồ uống trọn gói    : ${drinkCost.toLocaleString("vi-VN")} VNĐ
- Trang trí & Bánh kem     : ${decorCost.toLocaleString("vi-VN")} VNĐ
-----------------------------------------------------
TỔNG KẾT TÀI CHÍNH:
- TỔNG CHI PHÍ BỮA TIỆC   : ${totalPartyCost.toLocaleString("vi-VN")} VNĐ
- CHI PHÍ BÌNH QUÂN/KHÁCH : ${costPerGuest.toLocaleString("vi-VN")} VNĐ
- NGÂN SÁCH DỰ KIẾN BAN ĐẦU: ${targetBudget.toLocaleString("vi-VN")} VNĐ
- CHÊNH LỆCH NGÂN SÁCH     : ${budgetVariance.toLocaleString("vi-VN")} VNĐ
=====================================================
`;

// 4. In kết quả ra Console
console.log(budgetReport);