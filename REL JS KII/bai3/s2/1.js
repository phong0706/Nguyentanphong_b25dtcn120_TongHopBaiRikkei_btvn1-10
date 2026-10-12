const customerName = "Tran Minh Duc";
const customerAge = 20;
const membershipTier = "GOLD";
const movieName = "Dune: Part Two";
const movieAgeRating = 16;
const seatTypeCode = 2;
const isWeekday = true;
const basePrice = 100000;

let isOrderValid = true;

if (typeof basePrice !== "number" || isNaN(basePrice) || basePrice <= 0 ||
    typeof customerAge !== "number" || isNaN(customerAge) || customerAge <= 0) {
    isOrderValid = false;
    console.error("LỖI DỮ LIỆU: Giá vé gốc hoặc độ tuổi khách hàng không hợp lệ!");
}

let seatTypeName = "";
let seatSurcharge = 0;
let discountPercent = 0;
let pointRate = 0;
let membershipGift = "";
let boardingLane = "";

let discountAmount = 0;
let discountedTicketPrice = 0;
let finalPayment = 0;
let rewardPoints = 0;

if (isOrderValid) {
    if (movieAgeRating > 0 && customerAge < movieAgeRating) {
        isOrderValid = false;
        console.warn(`CẢNH BÁO KIỂM DUYỆT: Khách hàng ${customerName} (${customerAge} tuổi) không đủ điều kiện xem phim "${movieName}" (Yêu cầu độ tuổi tối thiểu: ${movieAgeRating}+). Giao dịch bị hủy bỏ!`);
    }
}

if (isOrderValid) {
    switch (seatTypeCode) {
        case 1:
            seatTypeName = "Standard";
            seatSurcharge = 0;
            break;
        case 2:
            seatTypeName = "VIP";
            seatSurcharge = 15000;
            break;
        case 3:
            seatTypeName = "Couple";
            seatSurcharge = 35000;
            break;
        default:
            isOrderValid = false;
            console.error(`LỖI NGHIỆP VỤ: Mã loại ghế ${seatTypeCode} không hợp lệ trong hệ thống rạp! Vui lòng chọn (1: Ghế thường, 2: Ghế VIP, 3: Ghế đôi).`);
            break;
    }
}

if (isOrderValid) {
    if (customerAge <= 12 || customerAge >= 60) {
        discountPercent = 30;
    } else if (customerAge > 12 && customerAge <= 22 && isWeekday === true) {
        discountPercent = 20;
    } else {
        discountPercent = 0;
    }
}

if (isOrderValid) {
    switch (membershipTier) {
        case "DIAMOND":
            pointRate = 0.10;
            membershipGift = "Combo 1 Bắp Rang + 2 Nước Ngọt";
            break;
        case "GOLD":
            pointRate = 0.07;
            membershipGift = "1 Phần Nước Ngọt Lớn";
            break;
        case "SILVER":
            pointRate = 0.05;
            membershipGift = "Không có";
            break;
        case "STANDARD":
            pointRate = 0.03;
            membershipGift = "Không có";
            break;
        default:
            pointRate = 0;
            membershipGift = "Không có";
            break;
    }
}

if (isOrderValid) {
    boardingLane = (membershipTier === "DIAMOND" || membershipTier === "GOLD") 
        ? "Lối Vào Ưu Tiên (VIP Priority Lane)" 
        : "Lối Vào Tiêu Chuẩn (Standard Lane)";
}

if (isOrderValid) {
    discountAmount = basePrice * (discountPercent / 100);
    discountedTicketPrice = basePrice - discountAmount;
    finalPayment = discountedTicketPrice + seatSurcharge;
    rewardPoints = finalPayment * pointRate;
}

if (isOrderValid) {
    const formatCurrency = (amount) => amount.toLocaleString("en-US");

    let ratingDisplay = "P (Mọi lứa tuổi)";
    if (movieAgeRating === 13) ratingDisplay = "C13";
    else if (movieAgeRating === 16) ratingDisplay = "C16";
    else if (movieAgeRating === 18) ratingDisplay = "C18";

    console.log("========================================");
    console.log("          HỆ THỐNG VÉ PHIM CGV / LOTTE CINEMA");
    console.log("             PHIẾU XÁC NHẬN GIAO DỊCH CRM");
    console.log("========================================");
    console.log(`Khách hàng          : ${customerName}`);
    console.log(`Độ tuổi             : ${customerAge} tuổi`);
    console.log(`Hạng thành viên     : ${membershipTier}`);
    console.log(`Phim                : ${movieName} (Phân loại: ${ratingDisplay})`);
    console.log(`Loại ghế            : ${seatTypeName}`);
    console.log(`Ngày chiếu          : ${isWeekday ? "Ngày thường (Thứ 2 - Thứ 6)" : "Cuối tuần (Thứ 7 - Chủ Nhật)"}`);
    console.log("----------------------------------------");
    console.log(`Giá vé gốc          : ${formatCurrency(basePrice)} VNĐ`);
    console.log(`Mức giảm giá        : ${discountPercent}% ${discountPercent === 30 ? "(Trẻ em / Người cao tuổi)" : discountPercent === 20 ? "(Học sinh/Sinh viên ngày thường)" : "(Không áp dụng)"}`);
    console.log(`Số tiền được giảm   : ${formatCurrency(discountAmount)} VNĐ`);
    console.log(`Phụ thu loại ghế    : ${formatCurrency(seatSurcharge)} VNĐ`);
    console.log("----------------------------------------");
    console.log(`TỔNG THANH TOÁN     : ${formatCurrency(finalPayment)} VNĐ`);
    console.log("----------------------------------------");
    console.log("QUYỀN LỢI CRM & DỊCH VỤ:");
    console.log(`Quà tặng kèm        : ${membershipGift}`);
    console.log(`Điểm thưởng tích lũy: ${formatCurrency(rewardPoints)} điểm (Tỷ lệ: ${pointRate * 100}%)`);
    console.log(`Lối soát vé         : ${boardingLane}`);
    console.log("========================================");
}