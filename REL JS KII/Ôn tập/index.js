let bookings = [
  {
    bookingCode: "CIN-001",
    customerName: "Nguyễn Văn An",
    movieTitle: "Ánh Trăng Cuối Phố",
    ticketCount: 2,
    pricePerTicket: 90000,
    totalAmount: 194400
  },
  {
    bookingCode: "CIN-002",
    customerName: "Trần Thị Bình",
    movieTitle: "Biệt Đội Sao Băng",
    ticketCount: 4,
    pricePerTicket: 90000,
    totalAmount: 349920
  },
  {
    bookingCode: "CIN-003",
    customerName: "Lê Minh Châu",
    movieTitle: "Mùa Hè Rực Lửa",
    ticketCount: 6,
    pricePerTicket: 110000,
    totalAmount: 641520
  }
];

// Bỏ khoảng trắng thừa: xóa hai đầu và gộp nhiều khoảng trắng liên tiếp thành một
function normalizeSpaces(text) {
  const words = text.trim().split(" ");
  const keptWords = [];
  for (let i = 0; i < words.length; i++) {
    if (words[i] !== "") {
      keptWords.push(words[i]);
    }
  }
  return keptWords.join(" ");
}
 
// Viết hoa chữ cái đầu mỗi từ, các chữ còn lại viết thường
function capitalizeWords(text) {
  const words = normalizeSpaces(text).split(" ");
  const result = [];
  for (let i = 0; i < words.length; i++) {
    if (words[i] !== "") {
      result.push(words[i].charAt(0).toUpperCase() + words[i].slice(1).toLowerCase());
    }
  }
  return result.join(" "); 
}
 
// Định dạng tiền tệ Việt Nam, ví dụ 641520 -> "641.520 VNĐ"
function formatCurrency(amount) {
  const digits = String(amount);
  let result = "";
  let count = 0;
  for (let i = digits.length - 1; i >= 0; i--) {
    result = digits.charAt(i) + result;
    count++;
    if (count % 3 === 0 && i > 0 && digits.charAt(i - 1) !== "-") {
      result = "." + result;
    }
  }
  return result + " VNĐ";
}
 
// Hỏi người dùng, trả về chuỗi đã bỏ khoảng trắng thừa; null nếu bấm Cancel
function askText(message) {
  const answer = prompt(message);
  if (answer === null) {
    return null;
  }
  return normalizeSpaces(answer);
}
 
// Yêu cầu nhập chuỗi không rỗng (nhập lại nếu sai); trả về chuỗi đã chuẩn hóa hoa đầu từ, null nếu Cancel
function inputRequiredName(message) {
  while (true) {
    const answer = askText(message);
    if (answer === null) {
      return null;
    }
    if (answer !== "") {
      return capitalizeWords(answer);
    }
    console.log("Không được để trống, vui lòng nhập lại.");
  }
}
 
// Kiểm tra chuỗi chỉ gồm các chữ số 0-9
function isDigitsOnly(text) {
  if (text === "") {
    return false;
  }
  for (let i = 0; i < text.length; i++) {
    if (text.charAt(i) < "0" || text.charAt(i) > "9") {
      return false;
    }
  }
  return true;
}
 
// Trả về lỗi đầu tiên của mã đặt vé (đã chuẩn hóa), "" nếu hợp lệ
function validateBookingCode(code) {
  if (code === "") {
    return "Chưa nhập mã đặt vé";
  }
  if (code.length < 6) {
    return "Độ dài nhỏ hơn 6 ký tự";
  }
  if (!code.startsWith("CIN-")) {
    return "Sai tiền tố \"CIN-\"";
  }
  if (code.includes(" ")) {
    return "Chứa khoảng trắng";
  }
  if (findBookingIndex(code) !== -1) {
    return "Mã đặt vé đã tồn tại";
  }
  return "";
}
 
// Trả về vị trí đơn đặt vé có mã code trong mảng, -1 nếu không có
function findBookingIndex(code) {
  for (let i = 0; i < bookings.length; i++) {
    if (bookings[i].bookingCode === code) {
      return i;
    }
  }
  return -1;
}
 
// Nhập đến khi được số nguyên > 0; trả về số đó, null nếu bấm Cancel
function inputPositiveInteger(message) {
  while (true) {
    const answer = askText(message);
    if (answer === null) {
      return null;
    }
    if (isDigitsOnly(answer) && Number(answer) > 0) {
      return Number(answer);
    }
    console.log("Giá trị không hợp lệ, vui lòng nhập số nguyên dương.");
  }
}
 
// Tính chi phí cơ sở, giảm giá, phí dịch vụ và tổng thanh toán
function calculateTotal(ticketCount, pricePerTicket) {
  const baseCost = ticketCount * pricePerTicket;
  let discount = 0;
  if (ticketCount >= 4) {
    discount = Math.round(baseCost * 0.1);
  }
  const serviceFee = Math.round((baseCost - discount) * 0.08);
  const totalAmount = baseCost - discount + serviceFee;
  return { baseCost, discount, serviceFee, totalAmount };
}
 
// In danh sách đơn đặt vé được truyền vào, kèm tổng số đơn và doanh thu
function displayBookings(list) {
  if (list.length === 0) {
    console.log("Danh sách đơn đặt vé trống");
    return;
  }
  let revenue = 0;
  for (let i = 0; i < list.length; i++) {
    const item = list[i];
    console.log((i + 1) + ". " + item.bookingCode + " - " + item.customerName + " - " + item.movieTitle);
    console.log("   SL: " + item.ticketCount + " | Giá: " + formatCurrency(item.pricePerTicket) +
      " | Tổng TT: " + formatCurrency(item.totalAmount));
    revenue += item.totalAmount;
  }
  console.log("Tổng: " + list.length + " đơn đặt vé – Doanh thu: " + formatCurrency(revenue));
}
 
// Hiển thị menu chương trình
function showMenu() {
  console.log("=====================================================");
  console.log("     HỆ THỐNG QUẢN LÝ ĐẶT VÉ MOONLIGHT CINEMA");
  console.log("=====================================================");
  console.log("1. Hiển thị danh sách đơn đặt vé");
  console.log("2. Thêm đơn đặt vé mới");
  console.log("3. Cập nhật đơn đặt vé");
  console.log("4. Xóa đơn đặt vé");
  console.log("5. Tìm kiếm đơn đặt vé theo tên phim");
  console.log("0. Thoát chương trình");
  console.log("=====================================================");
}
 
// Case 1: hiển thị toàn bộ danh sách
function handleDisplay() {
  displayBookings(bookings);
}
 
// Case 2: thêm đơn đặt vé mới
function handleAdd() {
  const rawCode = askText("Nhập mã đặt vé:");
  if (rawCode === null) {
    console.log("Đã hủy thao tác thêm.");
    return;
  }
  const bookingCode = rawCode.toUpperCase();
  const codeError = validateBookingCode(bookingCode);
  if (codeError !== "") {
    console.log("Lỗi: " + codeError);
    return;
  }
 
  const customerName = inputRequiredName("Nhập tên khách hàng:");
  if (customerName === null) {
    console.log("Đã hủy thao tác thêm.");
    return;
  }
 
  const movieTitle = inputRequiredName("Nhập tên phim:");
  if (movieTitle === null) {
    console.log("Đã hủy thao tác thêm.");
    return;
  }
 
  const ticketCount = inputPositiveInteger("Nhập số vé:");
  if (ticketCount === null) {
    console.log("Đã hủy thao tác thêm.");
    return;
  }
 
  const pricePerTicket = inputPositiveInteger("Nhập giá mỗi vé (VNĐ):");
  if (pricePerTicket === null) {
    console.log("Đã hủy thao tác thêm.");
    return;
  }
 
  const cost = calculateTotal(ticketCount, pricePerTicket);
  bookings.push({
    bookingCode: bookingCode,
    customerName: customerName,
    movieTitle: movieTitle,
    ticketCount: ticketCount,
    pricePerTicket: pricePerTicket,
    totalAmount: cost.totalAmount
  });
 
  console.log("========== HÓA ĐƠN ==========");
  console.log("Mã đặt vé      : " + bookingCode);
  console.log("Khách hàng     : " + customerName);
  console.log("Tên phim       : " + movieTitle);
  console.log("Số vé          : " + ticketCount);
  console.log("Giá mỗi vé     : " + formatCurrency(pricePerTicket));
  console.log("Chi phí cơ sở  : " + formatCurrency(cost.baseCost));
  console.log("Giảm giá       : " + formatCurrency(cost.discount));
  console.log("Phí dịch vụ    : " + formatCurrency(cost.serviceFee));
  console.log("Tổng thanh toán: " + formatCurrency(cost.totalAmount));
  console.log("Thêm đơn đặt vé thành công.");
}
 
// Case 3: cập nhật số vé và giá vé của một đơn
function handleUpdate() {
  const rawCode = askText("Nhập mã đặt vé cần cập nhật:");
  if (rawCode === null) {
    console.log("Đã hủy cập nhật.");
    return;
  }
  const code = rawCode.toUpperCase();
  const index = findBookingIndex(code);
  if (index === -1) {
    console.log("Không tìm thấy đơn đặt vé có mã " + code);
    return;
  }
 
  const newTicketCount = inputPositiveInteger("Nhập số vé mới:");
  if (newTicketCount === null) {
    console.log("Đã hủy cập nhật.");
    return;
  }
  const newPrice = inputPositiveInteger("Nhập giá mỗi vé mới (VNĐ):");
  if (newPrice === null) {
    console.log("Đã hủy cập nhật.");
    return;
  }
 
  const oldTotal = bookings[index].totalAmount;
  const cost = calculateTotal(newTicketCount, newPrice);
  bookings[index].ticketCount = newTicketCount;
  bookings[index].pricePerTicket = newPrice;
  bookings[index].totalAmount = cost.totalAmount;
 
  console.log("Cập nhật thành công.");
  console.log("Tổng thanh toán cũ: " + formatCurrency(oldTotal));
  console.log("Tổng thanh toán mới: " + formatCurrency(cost.totalAmount));
}
 
// Case 4: xóa đơn đặt vé sau khi xác nhận Y/N
function handleDelete() {
  const rawCode = askText("Nhập mã đặt vé cần xóa:");
  if (rawCode === null) {
    console.log("Đã hủy thao tác xóa.");
    return;
  }
  const code = rawCode.toUpperCase();
  const index = findBookingIndex(code);
  if (index === -1) {
    console.log("Không tìm thấy đơn đặt vé có mã " + code);
    return;
  }
 
  const confirmation = askText("Xác nhận xóa đơn " + code + "? (Y/N):");
  if (confirmation === "Y" || confirmation === "y") {
    bookings.splice(index, 1);
    console.log("Xóa thành công, còn " + bookings.length + " đơn");
  } else {
    console.log("Đã hủy thao tác xóa, còn " + bookings.length + " đơn");
  }
}
 
// Case 5: tìm kiếm đơn đặt vé theo tên phim (không phân biệt hoa thường)
function handleSearch() {
  const rawKeyword = askText("Nhập từ khóa tên phim:");
  if (rawKeyword === null || rawKeyword === "") {
    console.log("Chưa nhập từ khóa tìm kiếm");
    return;
  }
  const keyword = rawKeyword.toLowerCase();
  const results = [];
  for (let i = 0; i < bookings.length; i++) {
    if (bookings[i].movieTitle.toLowerCase().includes(keyword)) {
      results.push(bookings[i]);
    }
  }
  if (results.length === 0) {
    console.log("Không tìm thấy đơn đặt vé phù hợp");
    return;
  }
  displayBookings(results);
}
 
// Thoát: in báo cáo tổng kết (bonus 2) và lời chào
function handleExit() {
  console.log("==================================================");
  console.log("BÁO CÁO TỔNG KẾT ĐƠN ĐẶT VÉ");
  console.log("==================================================");
  if (bookings.length === 0) {
    console.log("Chưa có đơn đặt vé nào");
  } else {
    let revenue = 0;
    let highest = bookings[0];
    for (let i = 0; i < bookings.length; i++) {
      revenue += bookings[i].totalAmount;
      if (bookings[i].totalAmount > highest.totalAmount) {
        highest = bookings[i];
      }
    }
    const average = Math.round(revenue / bookings.length);
    console.log("Tổng số đơn đặt vé : " + bookings.length);
    console.log("Tổng doanh thu     : " + formatCurrency(revenue));
    console.log("Doanh thu trung bình: " + formatCurrency(average));
    console.log("Đơn cao nhất       : " + highest.bookingCode + " - " + formatCurrency(highest.totalAmount));
  }
  console.log("==================================================");
  console.log("Cảm ơn bạn đã sử dụng hệ thống Moonlight Cinema. Hẹn gặp lại!");
}
 
 
// Chạy menu liên tục đến khi người dùng chọn 0
function main() {
  let running = true;
  while (running) {
    showMenu();
    const choice = askText("Vui lòng nhập lựa chọn của bạn (0 - 5):");
    switch (choice) {
      case "1":
        handleDisplay();
        break;
      case "2":
        handleAdd();
        break;
      case "3":
        handleUpdate();
        break;
      case "4":
        handleDelete();
        break;
      case "5":
        handleSearch();
        break;
      case "0":
        handleExit();
        running = false;
        break;
      default:
        console.log("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 5.");
        break;
    }
  }
}
 
main();