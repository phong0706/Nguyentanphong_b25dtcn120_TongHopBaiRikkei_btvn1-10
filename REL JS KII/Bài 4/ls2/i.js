const basePriceSizeS = 35000;
const extraPriceSizeM = 6000;
const extraPriceSizeL = 10000;
const toppingPrice = 8000;

const orderSizes = "MLXSM";
const toppingCount = 2;
const isGoldMember = true;

let totalDrinkAmount = 0;

for (let orderIndex = 0; orderIndex < orderSizes.length; orderIndex++) {
  const currentDrinkSize = orderSizes[orderIndex];

  if (currentDrinkSize === "X") {
    continue;
  }

  if (currentDrinkSize === "S") totalDrinkAmount += basePriceSizeS;
  else if (currentDrinkSize === "M") totalDrinkAmount += (basePriceSizeS + extraPriceSizeM);
  else if (currentDrinkSize === "L") totalDrinkAmount += (basePriceSizeS + extraPriceSizeL);
}

let finalBillAmount = (totalDrinkAmount + toppingCount * toppingPrice) * (isGoldMember ? 0.9 : 1.0);
console.log("Tổng tiền hóa đơn:", finalBillAmount, "VNĐ");

/*
| Trường hợp kiểm thử | Dữ liệu đầu vào | Kết quả sai thực tế (Dùng break) | Kết quả đúng mong đợi (Dùng continue) |
| :--- | :--- | :--- | :--- |
| Chuỗi có ly bị hủy ở giữa | orderSizes = "MLXSM", toppingCount = 2, isGoldMember = true | Bỏ sót ly S, M cuối. Tổng tiền: 91800 VNĐ | Tính đủ M, L, S, M. Tổng tiền: 160200 VNĐ |
| Chuỗi không có ly hủy | orderSizes = "SML", toppingCount = 1, isGoldMember = false | Quét đủ. Tổng tiền: 129000 VNĐ | Quét đủ. Tổng tiền: 129000 VNĐ |
*/