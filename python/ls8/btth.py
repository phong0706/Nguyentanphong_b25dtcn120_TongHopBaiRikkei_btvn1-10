; 1. Xây dựng bộ khung chương trình và Bẫy lỗi
; Để chương trình chạy liên tục và không bị sập khi người dùng nhập sai kiểu dữ liệu (nhập chữ thay vì số ở Menu), bạn sẽ sử dụng vòng lặp while kết hợp với khối try...except.

; Vòng lặp chính: Dùng while True: để bao bọc toàn bộ menu chương trình.

; Bắt lỗi kiểu dữ liệu (Bẫy 4): > try:

; choice = int(input("Nhập lựa chọn của bạn: "))
; except ValueError:
;     print("Lựa chọn không hợp lệ, vui lòng nhập số!")
;     continue

; Rẽ nhánh menu (Bẫy 3): Sử dụng cấu trúc if choice == 1:, elif choice == 2:, v.v. Nếu choice không thuộc từ 1 đến 5, bạn in thông báo lỗi và lệnh cho vòng lặp quay lại từ đầu.

; 2. Mã hóa Chức năng 1: Chuẩn hóa và Thống kê
; Bạn sẽ sử dụng các phương thức xử lý chuỗi (string methods) tích hợp sẵn cực kỳ mạnh mẽ của Python:

; Loại bỏ khoảng trắng và Bẫy 1 & 2: chuoi.strip() sẽ cắt bỏ mọi khoảng trắng dư thừa ở hai đầu. Bạn dùng hàm này ngay khi nhận input() của tên tài khoản và mô tả để kiểm tra xem chuỗi có bị rỗng hay không.

; if len(user_name.strip()) == 0:
;     print("Tên tài khoản không được rỗng")

; Viết hoa tiêu đề: video_title.strip().title() sẽ giúp mỗi từ trong tiêu đề đều được viết hoa chữ cái đầu tiên một cách tự động.

; Đếm số từ trong mô tả: Lệnh video_desc.split() sẽ cắt chuỗi thành một danh sách (list) các từ dựa trên khoảng trắng. Bạn chỉ cần dùng hàm len() bọc ngoài danh sách đó để đếm tổng số từ.

; Xử lý danh sách hashtag: Nhập vào một chuỗi dài cách nhau bằng dấu phẩy, bạn tách chúng ra bằng chuoi.split(','). Để làm sạch từng hashtag, bạn có thể chạy một vòng lặp for đi qua từng phần tử và áp dụng hàm .strip().

; 3. Mã hóa Chức năng 2: Chuẩn hóa tên TikTok
; Chỉ cần hai hàm đơn giản kết hợp với phép nối chuỗi:

; Làm sạch và viết thường: ten_sach = user_name.strip().lower()

; Thêm ký tự @: ten_chuan = "@" + ten_sach

; 4. Mã hóa Chức năng 3: Thuật toán kiểm tra Hashtag
; Đây là phần kiểm tra logic đòi hỏi sự chặt chẽ nhất. Giả sử hashtag nhập vào được lưu trong biến tag, bạn thiết lập các câu lệnh if kiểm tra từng bẫy theo đúng thứ tự:

; Kiểm tra rỗng: if len(tag.strip()) == 0:

; Ký tự bắt đầu: Phương thức startswith() sẽ giúp bạn kiểm tra ký tự đầu tiên: if not tag.startswith('#'):

; Khoảng trắng: Dùng toán tử in để tìm khoảng trắng: if ' ' in tag:

; Độ dài: if len(tag) < 2:

; Ký tự hợp lệ: Để kiểm tra phần nội dung sau dấu # (từ vị trí thứ 1 trở đi, ký hiệu là tag[1:]) có chứa ký tự đặc biệt ngoài gạch dưới không, bạn thực hiện xóa tạm các dấu gạch dưới bằng cách thay thế chúng thành chuỗi rỗng, rồi dùng hàm isalnum() (hàm kiểm tra chỉ chứa chữ cái và số).

; noi_dung = tag[1:].replace('_', '')
; if not noi_dung.isalnum():

; 5. Mã hóa Chức năng 4: Tìm và Thay thế
; Thay vì phải dùng vòng lặp phức tạp, Python hỗ trợ sẵn việc này trên chuỗi:

; Kiểm tra từ khóa tồn tại: Tiếp tục dùng toán tử in (ví dụ: if search_word in video_desc:).

; Đếm số lần xuất hiện: so_lan = video_desc.count(search_word)

; Thay thế toàn bộ: mo_ta_moi = video_desc.replace(search_word, replace_word)


def main():
    user_name = ""
    video_title = ""
    video_desc = ""
    hashtag_list = []
    has_data = False

    while True:
        print("\n" + "="*50)
        print("HỆ THỐNG KIỂM DUYỆT VÀ CHUẨN HÓA NỘI DUNG TIKTOK")
        print("1. Nhập dữ liệu và xem báo cáo thống kê")
        print("2. Chuẩn hóa tên tài khoản TikTok")
        print("3. Kiểm tra hashtag hợp lệ")
        print("4. Tìm kiếm và thay thế từ khóa trong mô tả video")
        print("5. Thoát chương trình")
        print("="*50)

        try:
            menu_choice = int(input("Nhập lựa chọn của bạn (1-5): "))
        except ValueError:
            print("-> Lỗi: Lựa chọn không hợp lệ. Vui lòng nhập một số nguyên.")
            continue

        if menu_choice < 1 or menu_choice > 5:
            print("-> Lỗi: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
            continue

        if menu_choice == 1:
            while True:
                user_name = input("Nhập tên tài khoản người đăng: ")
                if len(user_name.strip()) == 0:
                    print("-> Lỗi: Tên tài khoản không được rỗng. Vui lòng nhập lại.")
                else:
                    break

            video_title = input("Nhập tiêu đề video: ")

            while True:
                video_desc = input("Nhập mô tả video: ")
                if len(video_desc.strip()) == 0:
                    print("-> Lỗi: Mô tả video không được rỗng. Vui lòng nhập lại.")
                else:
                    break

            raw_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
            has_data = True

            print("\n--- BÁO CÁO THỐNG KÊ ---")
            
            clean_username = user_name.strip()
            print(f"- Tên tài khoản: '{clean_username}'")
            
            clean_title = video_title.strip().title()
            print(f"- Tiêu đề chuẩn hóa: '{clean_title}'")
            
            clean_desc = video_desc.strip()
            print(f"- Mô tả chuẩn hóa: '{clean_desc}'")
            print(f"- Độ dài mô tả: {len(clean_desc)} ký tự")
            print(f"- Số lượng từ trong mô tả: {len(clean_desc.split())} từ")
            
            hashtag_list = [tag.strip() for tag in raw_hashtags.split(',') if tag.strip() != ""]
            print(f"- Danh sách hashtag: {hashtag_list}")
            print(f"- Số lượng hashtag: {len(hashtag_list)}")
            
            print(f"- Mô tả in thường: '{clean_desc.lower()}'")
            print(f"- Mô tả in hoa: '{clean_desc.upper()}'")

        elif menu_choice == 2:
            if not has_data:
                print("-> Cảnh báo: Vui lòng nhập dữ liệu ở Chức năng 1 trước!")
                continue
            
            print(f"\n- Tên tài khoản ban đầu: '{user_name}'")
            standardized_username = "@" + user_name.strip().lower()
            print(f"- Tên tài khoản chuẩn hóa: '{standardized_username}'")
            
            user_name = standardized_username

        elif menu_choice == 3:
            if not has_data:
                print("-> Cảnh báo: Vui lòng nhập dữ liệu ở Chức năng 1 trước!")
                continue

            new_hashtag = input("Nhập hashtag cần kiểm tra: ")
            clean_tag = new_hashtag.strip()

            if len(clean_tag) == 0:
                print("-> Lỗi: Hashtag không được rỗng.")
            elif not clean_tag.startswith('#'):
                print("-> Lỗi: Hashtag phải bắt đầu bằng ký tự '#'.")
            elif ' ' in clean_tag:
                print("-> Lỗi: Hashtag không được chứa khoảng trắng.")
            elif len(clean_tag) < 2:
                print("-> Lỗi: Hashtag phải có ít nhất 2 ký tự.")
            else:
                tag_content = clean_tag[1:]
                content_to_check = tag_content.replace('_', '')
                
                if not content_to_check.isalnum():
                    print("-> Lỗi: Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự '#'.")
                else:
                    print("-> Thông báo: Hashtag hợp lệ.")
                    hashtag_list.append(clean_tag)
                    print(f"Danh sách hashtag hiện tại: {hashtag_list}")

        elif menu_choice == 4:
            if not has_data:
                print("-> Cảnh báo: Vui lòng nhập dữ liệu ở Chức năng 1 trước!")
                continue

            search_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")

            if search_word in video_desc:
                word_count = video_desc.count(search_word)
                video_desc = video_desc.replace(search_word, replace_word)
                
                print("\n--- KẾT QUẢ THAY THẾ ---")
                print(f"- Số lần xuất hiện của từ khóa '{search_word}': {word_count}")
                print(f"- Mô tả sau khi thay thế: '{video_desc}'")
            else:
                print(f"-> Thông báo: Không tìm thấy từ khóa '{search_word}' trong mô tả video.")

        elif menu_choice == 5:
            print("Thoát chương trình. Tạm biệt!")
            break

if __name__ == "__main__":
    main()