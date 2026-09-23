# Câu 1: Lỗi IndexError: tuple index out of range

# Nguyên nhân: Lỗi này xảy ra khi bạn cố gắng truy cập vào một vị trí (index) không tồn tại trong danh sách hoặc tuple.

# Tại sao Levi chạy được mà SofM lại sập? Tuple của Levi có 3 phần tử ("Levi", 120, 2500), tương ứng với các index 0, 1, 2. Dòng lệnh r = p[2] lấy giá trị 2500 rất trơn tru. Tuy nhiên, tuple của SofM chỉ có 2 phần tử ("SofM", 150), tức là chỉ có index 0 và 1. Khi chương trình cố gắng gọi p[2] cho SofM, nó không tìm thấy dữ liệu, dẫn đến lỗi "vượt quá giới hạn" (out of range) và làm sập hệ thống.

# Câu 2: Vấn đề với dữ liệu của Optimus

# Nếu dữ liệu của SofM được sửa xong, vòng lặp sẽ chạy đến Optimus ("Optimus", 100, "N/A"). Dòng lệnh r = p[2] sẽ lấy được chuỗi chữ "N/A".

# Chương trình sẽ sập ở dòng: b = (m * 10) + (int(r) * 0.5)

# Tên lỗi in ra: ValueError. Lý do là hàm int() chỉ có thể chuyển đổi các chuỗi chứa chữ số (ví dụ: "2500") thành số nguyên. Khi bạn yêu cầu hệ thống ép kiểu chữ "N/A" thành số, nó sẽ báo lỗi giá trị không hợp lệ.

# Câu 3: Kỹ năng Debug bằng lệnh print()

# Chèn dòng print("Đang xử lý:", p) ngay dưới for p in ds: là một phương pháp "đánh dấu vết" (tracing) cực kỳ hiệu quả. Khi chương trình xử lý hàng ngàn dữ liệu và bị sập ở giữa chừng, dòng lệnh này sẽ in ra màn hình dữ liệu cuối cùng đang được xử lý trước khi lỗi xảy ra. Nhờ đó, bạn lập tức khoanh vùng được vị trí chứa "dữ liệu bẩn" mà không cần dò lại từ đầu.

# Câu 4: Chuẩn hóa Clean Code (Tên biến)
# Cách đặt tên hiện tại quá ngắn gọn và viết tắt, không mang lại ý nghĩa cho người đọc. Căn cứ theo nguyên tắc Clean Code, bạn nên đổi lại như sau:

# ds -> player_records (hoặc data_list)

# p -> record (hoặc player)

# t -> name

# m -> matches

# r -> mmr

# b -> bonus (hoặc bonus_rp)


player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (int(mmr) * 0.5)

def process_bonuses(records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        name = record[0] 
        
        try:
            matches = record[1]
            mmr = record[2]  
            
            bonus = calculate_bonus(matches, mmr)
            
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
            
        except IndexError:
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
            
    print("--- HOÀN TẤT ---")

process_bonuses(player_records)