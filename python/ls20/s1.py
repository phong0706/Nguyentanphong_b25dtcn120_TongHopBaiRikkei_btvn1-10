import os
import logging
import unittest

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

class Wallet:
    def __init__(self):
        self._balance = 0

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount: int):
        if amount <= 0:
            raise InvalidAmountError(f"Attempted to process {amount} VND.")
        self._balance += amount

    def transfer(self, amount: int):
        if amount <= 0:
            raise InvalidAmountError(f"Attempted to process {amount} VND.")
        if amount > self._balance:
            raise InsufficientBalanceError(
                f"Attempted to transfer {amount} VND with balance "
                f"{self._balance} VND."
            )
        self._balance -= amount


class TestWallet(unittest.TestCase):
    def setUp(self):
        self.wallet = Wallet()

    def test_deposit_success(self):
        self.wallet.deposit(500000)
        self.assertEqual(self.wallet.balance, 500000)

    def test_transfer_insufficient_balance(self):
        self.wallet.deposit(300000)
        with self.assertRaises(InsufficientBalanceError):
            self.wallet.transfer(500000)

    def test_invalid_amount(self):
        with self.assertRaises(InvalidAmountError):
            self.wallet.deposit(-100000)


def run_app():
    my_wallet = Wallet()
    while True:
        print("\n========== VÍ MOMO GIẢ LẬP ==========")
        print("1. Nạp tiền vào ví")
        print("2. Chuyển tiền")
        print("3. Xem lịch sử hệ thống")
        print("4. Xem số dư tài khoản")
        print("5. Thoát chương trình")
        print("===============================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("\n--- NẠP TIỀN VÀO VÍ ---")
            try:
                amount_input = input("Nhập số tiền cần nạp: ")
                amount = int(amount_input)
                
                my_wallet.deposit(amount)
                print(f"\nNạp tiền thành công: +{amount:,} VND")
                print(f"Số dư hiện tại: {my_wallet.balance:,} VND")
                logging.info(
                    f"Deposit successful: +{amount} VND. "
                    f"Current Balance: {my_wallet.balance}"
                )
            except InvalidAmountError as e:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                logging.error(f"InvalidAmountError: {str(e)}")
            except ValueError:
                print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
                logging.error("ValueError: Invalid numeric input for deposit.")

        elif choice == "2":
            print("\n--- CHUYỂN TIỀN ---")
            phone = input("Nhập số điện thoại người nhận: ").strip()

            if len(phone) != 10 or not phone.isdigit():
                print("Lỗi: Số điện thoại phải đúng định dạng 10 chữ số.")
                continue

            try:
                amount_input = input("Nhập số tiền cần chuyển: ")
                amount = int(amount_input)

                if amount >= 10000000:
                    logging.warning(
                        f"High value transaction detected: {amount} VND to {phone}"
                    )

                my_wallet.transfer(amount)
                print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
                print(f"Số tiền đã chuyển: {amount:,} VND")
                print(f"Số dư còn lại: {my_wallet.balance:,} VND")
                logging.info(
                    f"Transfer successful: -{amount} VND to {phone}. "
                    f"Current Balance: {my_wallet.balance}"
                )
            except InvalidAmountError as e:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                logging.error(f"InvalidAmountError: {str(e)}")
            except InsufficientBalanceError as e:
                print("Giao dịch thất bại: Số dư của bạn không đủ.")
                print(f"Số dư hiện tại: {my_wallet.balance:,} VND")
                logging.error(f"InsufficientBalanceError: {str(e)}")
            except ValueError:
                print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
                logging.error("ValueError: Invalid numeric input for transfer.")

        elif choice == "3":
            print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
            if not os.path.exists("momo_transactions.log"):
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
                continue

            with open("momo_transactions.log", "r", encoding="utf-8") as f:
                lines = f.readlines()

            if not lines:
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
                continue

            for idx, log in enumerate(lines[-5:], 1):
                print(f"{idx}. {log.strip()}")

        elif choice == "4":
            print("\n--- SỐ DƯ VÍ MOMO ---")
            print(f"Số dư hiện tại: {my_wallet.balance:,} VND")
            logging.info(f"Balance checked. Current Balance: {my_wallet.balance}")

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ")
            logging.info("System shutdown")
            break

        else:
            print("Lỗi: Chức năng không hợp lệ, vui lòng chọn lại.")


if __name__ == "__main__":
    run_app()
    # unittest.main()
    
    
    
    # 1. Tại sao chương trình in ra ZeroDivisionError: division by zero?Lỗi này xảy ra khi máy tính thực hiện phép chia cho số 0. Trong ngữ cảnh thể thao điện tử, công thức tính KDA thường là (Kills + Assists) / Deaths. Nếu một tuyển thủ (ví dụ: ShowMaker) có số mạng bị hạ gục (Deaths) bằng 0, khi ráp vào công thức, chương trình sẽ lấy tổng mạng hạ gục và hỗ trợ chia cho 0. Về mặt toán học cũng như trong lập trình Python, phép toán này không hợp lệ và sẽ ném ra lỗi ZeroDivisionError làm sập chương trình.2. Nếu xóa ShowMaker, khi xử lý đến Chovy sẽ ra lỗi (Exception) gì?Vì không nhìn thấy cấu trúc dữ liệu thực tế của bạn, rất khó để chốt chính xác tên lỗi. Tuy nhiên, theo logic thông thường khi xử lý dữ liệu từ file hoặc danh sách, nếu Chovy gây ra lỗi, khả năng cao rơi vào các trường hợp sau:TypeError hoặc ValueError: Nếu dữ liệu Kills/Deaths/Assists của Chovy bị nhập sai định dạng (ví dụ: là chữ thay vì số), chương trình không thể thực hiện phép tính toán học.KeyError hoặc IndexError: Nếu dữ liệu của Chovy bị thiếu hụt một trường thông tin nào đó (không có cột Deaths) khiến việc gọi dữ liệu bị sai vị trí.3. Đánh giá cách đặt tên biến và đề xuất theo Clean CodeCác biến ds, x, n, k, d, a là những cái tên tối nghĩa, khiến người đọc phải tự suy đoán ngữ cảnh. Nó vi phạm nguyên tắc "Code tự giải thích" (Self-documenting code).Để code trở nên rõ ràng và tuân thủ chuẩn mực, bạn nên đổi tên các biến sang tiếng Anh toàn bộ như sau:ds $\rightarrow$ player_list (Danh sách tuyển thủ)x $\rightarrow$ player_data (Dữ liệu của một tuyển thủ cụ thể)n $\rightarrow$ player_name (Tên tuyển thủ)k $\rightarrow$ killsd $\rightarrow$ deathsa $\rightarrow$ assists4. Lợi ích của việc tách riêng hàm tính KDA theo nguyên tắc DRYNguyên tắc DRY (Don't Repeat Yourself) yêu cầu không lặp lại logic ở nhiều nơi. Việc tách ra thành hàm calculate_kda(kills, deaths, assists) mang lại hai giá trị lớn:Bảo trì tập trung: Nếu luật tính KDA thay đổi (ví dụ: quy ước những ai 0 death thì chia cho 1 để ra Perfect KDA), bạn chỉ cần sửa logic đúng một lần bên trong hàm này, thay vì phải đi dò tìm và sửa phép tính ở mọi nơi trong chương trình.Tái sử dụng & Đọc hiểu nhanh: Bạn có thể gọi hàm này ở bất kỳ đâu để tính KDA cho toàn đội, cho giải đấu hoặc cho từng cá nhân. Khi nhìn vào hàm main, người đọc chỉ thấy calculate_kda(...) là hiểu ngay mục đích thay vì phải dịch một đoạn công thức toán học thô.