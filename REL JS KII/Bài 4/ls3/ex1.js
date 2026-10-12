// Khai báo mảng chứa chuỗi gọi món của từng bàn
// Bàn 1: "MLTT" (42k + 48k + 10k + 10k = 110k) -> Vượt 100k
// Bàn 2: "SSX" (35k + 35k + 0 = 70k) -> Có món hủy X, không vượt 100k
// Bàn 3: "LLTT" (48k + 48k + 10k + 10k = 116k) -> Vượt 100k
const tables = ["MLTT", "SSX", "LLTT"]; 

let totalShiftRevenue = 0; // Biến cộng dồn doanh thu cả ca

console.log("=== HỆ THỐNG POS HIGHLANDS COFFEE ===\n");

// Vòng lặp ngoài: Duyệt qua từng bàn khách
for (let i = 0; i < tables.length; i++) {
    let tableOrder = tables[i];
    let tableTotalBeforeDiscount = 0;
    
    console.log(`--- HÓA ĐƠN BÀN ${i + 1} ---`);
    console.log(`Chuỗi gọi món: ${tableOrder}`);

    // Vòng lặp trong: Duyệt qua từng món ăn của bàn hiện tại
    for (let j = 0; j < tableOrder.length; j++) {
        let item = tableOrder[j];

        // Nếu gặp món hủy (X), lập tức bỏ qua và chạy sang món tiếp theo
        if (item === 'X') {
            console.log(` - Món thứ ${j + 1}: Hủy (X) -> 0 VNĐ`);
            continue; 
        }

        // Tính giá tiền theo mã món
        let itemPrice = 0;
        if (item === 'S') {
            itemPrice = 35000;
        } else if (item === 'M') {
            itemPrice = 42000;
        } else if (item === 'L') {
            itemPrice = 48000;
        } else if (item === 'T') {
            itemPrice = 10000;
        }

        console.log(` - Món thứ ${j + 1}: Size/Topping '${item}' -> ${itemPrice} VNĐ`);
        tableTotalBeforeDiscount += itemPrice;
    }

    // Áp dụng quy tắc chiết khấu nếu hóa đơn bàn > 100.000 VNĐ
    let finalTableTotal = tableTotalBeforeDiscount;
    if (tableTotalBeforeDiscount > 100000) {
        let discount = tableTotalBeforeDiscount * 0.10; // Giảm 10%
        finalTableTotal = tableTotalBeforeDiscount - discount;
        console.log(`=> Tổng tạm tính: ${tableTotalBeforeDiscount} VNĐ. Chiết khấu 10%: -${discount} VNĐ`);
    } else {
        console.log(`=> Tổng tạm tính: ${tableTotalBeforeDiscount} VNĐ (Không đủ điều kiện giảm giá)`);
    }

    // Chốt hóa đơn bàn và cộng vào tổng doanh thu ca
    console.log(`=> THỰC THU BÀN ${i + 1}: ${finalTableTotal} VNĐ\n`);
    totalShiftRevenue += finalTableTotal;
}

console.log("========================================");
console.log(`TỔNG DOANH THU CA LÀM VIỆC: ${totalShiftRevenue} VNĐ`);
console.log("========================================");