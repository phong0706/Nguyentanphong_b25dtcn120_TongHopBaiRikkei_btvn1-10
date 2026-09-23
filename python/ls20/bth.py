import logging
import os

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def calculate_total_revenue(ticket_list):
    total = 0.0
    for ticket in ticket_list:
        if "price" not in ticket:
            raise KeyError("price")
        if ticket.get("status") == "Booked":
            total += float(ticket["price"])
    return total

def display_tickets(tickets):
    print("\n--- DANH SÁCH VÉ ---")
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return
    print(f"{'Mã Vé':<7}| {'Tên Khách Hàng':<17}| {'Giá Vé':<8}| {'Chỗ Ngồi':<9}| {'Trạng Thái'}")
    print("-" * 60)
    try:
        for t in tickets:
            if "seat" not in t:
                raise KeyError("seat")
            seat_str = f"{t['seat'][0]}-{t['seat'][1]}"
            status_str = t['status']
            if t['status'] == "Cancelled":
                status_str += " [ĐÃ HỦY]"
            print(f"{t['ticket_id']:<7}| {t['buyer_name']:<17}| {t['price']:<8}| {seat_str:<9}| {status_str}")
        logging.info("User viewed ticket list.")
    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
        logging.error(f"Missing key while displaying ticket: '{e.args[0]}'")
    print("-" * 60)

def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip()
    if any(t.get("ticket_id") == ticket_id for t in tickets):
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
        return

    buyer_name = input("Nhập tên khách hàng: ").strip()
    
    while True:
        try:
            price_input = input("Nhập giá vé: ").strip()
            price = float(price_input)
            if price <= 0:
                print("\nGiá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nGiá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    area = input("Nhập khu vực ghế: ").strip()
    
    while True:
        try:
            seat_num = int(input("Nhập số ghế: ").strip())
            break
        except ValueError:
            print("\nSố ghế phải là số. Vui lòng nhập lại.")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (area, seat_num)
    }
    tickets.append(new_ticket)
    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")

def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip()
    ticket = next((t for t in tickets if t.get("ticket_id") == ticket_id), None)
    
    if not ticket:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return

    new_area = input("Nhập khu vực ghế mới: ").strip()
    
    while True:
        try:
            new_seat_num = int(input("Nhập số ghế mới: ").strip())
            break
        except ValueError:
            print("\nSố ghế phải là số nguyên. Vui lòng nhập lại.")

    ticket["seat"] = (new_area, new_seat_num)
    print(f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_area}-{new_seat_num}.")
    logging.info(f"Seat changed for ticket {ticket_id} to {new_area}-{new_seat_num}")

def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip()
    ticket = next((t for t in tickets if t.get("ticket_id") == ticket_id), None)
    
    if not ticket:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
        return

    if ticket["status"] == "Cancelled":
        print(f"\nVé {ticket_id} đã ở trạng thái Cancelled trước đó.")
        return

    ticket["status"] = "Cancelled"
    print(f"\nThành công: Vé {ticket_id} đã được hủy.")
    logging.warning(f"Ticket {ticket_id} has been cancelled.")

def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")
    booked_count = sum(1 for t in tickets if t.get("status") == "Booked")
    cancelled_count = sum(1 for t in tickets if t.get("status") == "Cancelled")
    
    try:
        total_revenue = calculate_total_revenue(tickets)
        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {total_revenue}")
        logging.info(f"Revenue report generated. Total: {total_revenue}")
    except KeyError as e:
        print("Lỗi: Một vai đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")
        logging.error(f"Missing key while calculating revenue: '{e.args[0]}'")


if __name__ == "__main__":
    ticket_db = [
        {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
        {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
        {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
    ]
    
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_tickets(ticket_db)
        elif choice == "2":
            book_ticket(ticket_db)
        elif choice == "3":
            change_seat(ticket_db)
        elif choice == "4":
            cancel_ticket(ticket_db)
        elif choice == "5":
            calculate_revenue(ticket_db)
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
            logging.info("Ticket management system closed.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")