import abc
import sys


class BaseAccount(abc.ABC):
    bank_name = "Vietcombank"

    def __init__(self, account_number, owner_name, initial_balance=0.0):
        # Validate account number
        if not self.validate_account_number(account_number):
            raise ValueError("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
        
        self._account_number = account_number
        self.__balance = float(initial_balance)
        self.owner_name = owner_name  # Gọi setter để chuẩn hóa tên

    @property
    def account_number(self):
        return self._account_number

    @property
    def owner_name(self):
        return self._owner_name

    @owner_name.setter
    def owner_name(self, value):
        if not isinstance(value, str):
            raise TypeError("Tên chủ tài khoản phải là chuỗi ký tự.")
        # Chuẩn hóa tên: In hoa, loại bỏ khoảng trắng thừa
        self._owner_name = " ".join(value.strip().split()).upper()

    @property
    def balance(self):
        return self.__balance

    # Phương thức hỗ trợ các lớp con cập nhật số dư do __balance là thuộc tính private
    def _update_balance(self, amount):
        self.__balance += amount

    @abc.abstractmethod
    def deposit(self, amount):
        pass

    @abc.abstractmethod
    def withdraw(self, amount):
        pass

    # Nạp chồng toán tử cộng __add__
    def __add__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance

    # Nạp chồng toán tử so sánh __lt__
    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance

    @staticmethod
    def validate_account_number(account_number):
        return isinstance(account_number, str) and account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name


class SavingsAccount(BaseAccount):
    def __init__(self, account_number, owner_name, interest_rate, initial_balance=0.0):
        super().__init__(account_number, owner_name, initial_balance)
        self.interest_rate = float(interest_rate)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._update_balance(amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0.")
        fee = amount * 0.02
        total_deduct = amount + fee
        if self.balance < total_deduct:
            raise ValueError(f"Không đủ số dư! Cần {total_deduct:,.0f} VND (đã bao gồm phí 2% rút trước hạn), số dư hiện tại: {self.balance:,.0f} VND.")
        self._update_balance(-total_deduct)
        return fee

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self._update_balance(interest)
        return interest


class CreditAccount(BaseAccount):
    def __init__(self, account_number, owner_name, credit_limit=20000000.0, initial_balance=0.0):
        # Lưu ý: Tài khoản Credit cho phép khởi tạo số dư âm
        super().__init__(account_number, owner_name, initial_balance)
        self.credit_limit = float(credit_limit)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._update_balance(amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0.")
        # Cho phép rút tiền ngay cả khi số dư về âm, miễn là balance - amount >= -credit_limit
        if self.balance - amount < -self.credit_limit:
            raise ValueError("Vượt quá hạn mức thấu chi cho phép.")
        self._update_balance(-amount)


class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        # Hoàn tiền 1% cho các giao dịch trực tuyến lớn hơn 5,000,000 VND
        if amount > 5000000:
            return amount * 0.01
        return 0.0


class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    def __init__(self, account_number, owner_name, interest_rate, initial_balance=0.0):
        super().__init__(account_number, owner_name, interest_rate, initial_balance)

    def deposit(self, amount):
        # Thực hiện nạp tiền bình thường vào tài khoản tiết kiệm
        super().deposit(amount)
        # Kích hoạt hoàn tiền nếu giao dịch/nạp tiền lớn hơn 5,000,000 VND
        reward = self.cashback_reward(amount)
        if reward > 0:
            self._update_balance(reward)
            return reward
        return 0.0


# =====================================================================
# 3. Yêu cầu nghiệp vụ (Cổng thanh toán & Duck Typing)
# =====================================================================

class VNPayGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND.")
        print(f"Số dư mới: {account.balance:,.0f} VND.")
        return True


class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống Viettel Money]: Đang xử lý giao dịch cho tài khoản {account.account_number}...")
        account.withdraw(amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND.")
        print(f"Số dư mới: {account.balance:,.0f} VND.")
        return True


# Cổng thanh toán lỗi để test Bẫy 4
class InvalidGateway:
    pass


def process_payment(payment_gateway, account, amount):
    # Chứng minh Duck Typing bằng cách kiểm tra thuộc tính động
    try:
        if not hasattr(payment_gateway, "execute_pay"):
            raise AttributeError("Cổng thanh toán không hợp lệ hoặc chưa được tích hợp")
        return payment_gateway.execute_pay(account, amount)
    except AttributeError as e:
        print(f"\n[Lỗi Duck Typing (Bẫy 4)]: {e}")
        raise


# =====================================================================
# 4. Hệ Thống Menu CLI
# =====================================================================

def print_separator():
    print("=" * 60)

def main():
    accounts = []
    current_account = None

    # Tạo sẵn một vài tài khoản demo để dễ so sánh ở Chức năng 5
    # TRAN THI BINH - Số dư: 15,000,000 VND (Tiết kiệm)
    try:
        demo_acc = SavingsAccount("0987654321", "TRAN THI BINH", 0.05, 15000000.0)
        accounts.append(demo_acc)
    except Exception:
        pass

    while True:
        print_separator()
        print(f"===== {BaseAccount.bank_name.upper()} DIGIBANK PRO SIMULATOR =====")
        if current_account:
            print(f"[*] Tài khoản đang chọn: {current_account.owner_name} ({current_account.account_number})")
            print(f"[*] Số dư hiện tại: {current_account.balance:,.0f} VND")
        else:
            print("[*] Chưa chọn tài khoản hoạt động nào.")
        print_separator()
        print("1. Mở tài khoản mới (Chọn loại tài khoản)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)")
        print("4. Tích lũy / Áp dụng lãi suất định kỳ")
        print("5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)")
        print("6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)")
        print("7. Chạy chẩn đoán tự động các bẫy dữ liệu (Edge Cases)")
        print("8. Thoát chương trình")
        print_separator()

        choice = input("Chọn chức năng (1-8): ").strip()

        if choice == "1":
            print("\n--- CHỌN LOẠI TÀI KHOẢN ---")
            print("1. Savings Account (Tài khoản Tiết kiệm)")
            print("2. Credit Account (Tài khoản Tín dụng)")
            print("3. Hybrid Account (Tài khoản Đa năng)")
            
            type_choice = input("Chọn loại tài khoản (1-3): ").strip()
            if type_choice not in ["1", "2", "3"]:
                print("Lựa chọn không hợp lệ!")
                continue

            acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
            if not BaseAccount.validate_account_number(acc_num):
                print(f"Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
                continue

            # Kiểm tra số tài khoản đã tồn tại chưa
            if any(acc.account_number == acc_num for acc in accounts):
                print("Số tài khoản này đã tồn tại trên hệ thống!")
                continue

            owner = input("Nhập tên chủ tài khoản: ")
            
            try:
                initial_bal_str = input("Nhập số dư ban đầu (VND, mặc định 0): ").strip()
                initial_bal = float(initial_bal_str) if initial_bal_str else 0.0
            except ValueError:
                print("Số dư ban đầu phải là một số hợp lệ.")
                continue

            if type_choice == "1":
                try:
                    rate_str = input("Nhập lãi suất năm (ví dụ 0.05 tương đương 5%): ").strip()
                    rate = float(rate_str) if rate_str else 0.05
                    new_acc = SavingsAccount(acc_num, owner, rate, initial_bal)
                    accounts.append(new_acc)
                    current_account = new_acc
                    print(f"\nMở tài khoản Tiết kiệm thành công!")
                    print(f"Chủ tài khoản: {new_acc.owner_name}")
                except Exception as e:
                    print(f"Lỗi khi mở tài khoản: {e}")

            elif type_choice == "2":
                try:
                    limit_str = input("Nhập hạn mức tín dụng (mặc định 20,000,000): ").strip()
                    limit = float(limit_str) if limit_str else 20000000.0
                    new_acc = CreditAccount(acc_num, owner, limit, initial_bal)
                    accounts.append(new_acc)
                    current_account = new_acc
                    print(f"\nMở tài khoản Tín dụng thành công!")
                    print(f"Chủ tài khoản: {new_acc.owner_name}")
                except Exception as e:
                    print(f"Lỗi khi mở tài khoản: {e}")

            elif type_choice == "3":
                try:
                    rate_str = input("Nhập lãi suất năm (ví dụ 0.05 tương đương 5%): ").strip()
                    rate = float(rate_str) if rate_str else 0.05
                    new_acc = HybridAccount(acc_num, owner, rate, initial_bal)
                    accounts.append(new_acc)
                    current_account = new_acc
                    print(f"\nMở tài khoản Đa năng Hybrid thành công!")
                    print(f"Chủ tài khoản: {new_acc.owner_name}")
                except Exception as e:
                    print(f"Lỗi khi mở tài khoản: {e}")

        elif choice == "2":
            if not current_account:
                print("\nHệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            print("\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
            print(f"Loại tài khoản: {current_account.__class__.__name__}")
            print(f"Ngân hàng: {current_account.bank_name}")
            print(f"Số tài khoản: {current_account.account_number}")
            print(f"Chủ tài khoản: {current_account.owner_name}")
            print(f"Số dư: {current_account.balance:,.0f} VND")
            
            if isinstance(current_account, SavingsAccount):
                print(f"Lãi suất: {current_account.interest_rate * 100:.1f}% / năm")
            if isinstance(current_account, CreditAccount):
                print(f"Hạn mức tín dụng: {current_account.credit_limit:,.0f} VND")
            
            # Kiểm tra kỹ thuật đa kế thừa: In ra danh sách MRO
            mro_list = [cls.__name__ for cls in current_account.__class__.__mro__]
            print(f"Thứ tự kế thừa (MRO): {' -> '.join(mro_list)}")

        elif choice == "3":
            if not current_account:
                print("\nHệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")
            tx_choice = input("Chọn giao dịch (1-2): ").strip()

            if tx_choice == "1":
                try:
                    amount = float(input("Nhập số tiền nạp: ").strip())
                    # Đa hình: gọi deposit
                    reward = current_account.deposit(amount)
                    print("Nạp tiền thành công!")
                    # Nếu là HybridAccount và có thưởng hoàn tiền
                    if isinstance(current_account, HybridAccount) and reward and reward > 0:
                        print(f"[Ưu đãi Premium]: Bạn được hoàn tiền 1% ({reward:,.0f} VND) vào tài khoản!")
                    print(f"Số dư mới: {current_account.balance:,.0f} VND")
                except ValueError as e:
                    print(f"Lỗi giao dịch: Số tiền không hợp lệ hoặc {e}")
                except Exception as e:
                    print(f"Lỗi giao dịch: {e}")

            elif tx_choice == "2":
                try:
                    amount = float(input("Nhập số tiền cần rút: ").strip())
                    old_bal = current_account.balance
                    
                    # Đa hình: gọi withdraw
                    fee = current_account.withdraw(amount)
                    
                    print("Rút tiền thành công!")
                    print(f"Số tiền rút: {amount:,.0f} VND")
                    if isinstance(current_account, SavingsAccount): # Bao gồm cả HybridAccount
                        # fee được trả về từ withdraw của SavingsAccount
                        print(f"Phí phạt rút trước hạn (2%): {fee:,.0f} VND")
                    elif isinstance(current_account, CreditAccount):
                        if current_account.balance < 0:
                            print("(Sử dụng hạn mức thấu chi)")
                    print(f"Số dư còn lại: {current_account.balance:,.0f} VND")
                except ValueError as e:
                    print(f"Lỗi giao dịch: {e}")
                except Exception as e:
                    print(f"Lỗi giao dịch: {e}")

        elif choice == "4":
            if not current_account:
                print("\nHệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            if hasattr(current_account, "apply_interest"):
                print("\n--- TÍNH LÃI ĐỊNH KỲ ---")
                old_bal = current_account.balance
                interest = current_account.apply_interest()
                print(f"Số dư trước tính lãi: {old_bal:,.0f} VND")
                print(f"Lãi suất năm: {current_account.interest_rate * 100:.1f}%")
                print(f"Tiền lãi nhận được: +{interest:,.0f} VND")
                print(f"Số dư mới sau khi cộng lãi: {current_account.balance:,.0f} VND")
            else:
                print("\nTài khoản hiện tại không hỗ trợ tính năng nhận lãi định kỳ (Chỉ hỗ trợ Savings và Hybrid).")

        elif choice == "5":
            if not current_account:
                print("\nHệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            print("\n--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")
            print(f"Tài khoản hiện tại (A): {current_account.owner_name} (Số dư: {current_account.balance:,.0f} VND)")
            
            other_accounts = [acc for acc in accounts if acc.account_number != current_account.account_number]
            if not other_accounts:
                print("\nKhông có tài khoản khác trong hệ thống để thực hiện so sánh hoặc gộp.")
                print("Mẹo: Hãy dùng Chức năng 1 để tạo thêm tài khoản khác hoặc dùng tài khoản demo 0987654321.")
                continue

            print("\nDanh sách tài khoản đối ứng trong hệ thống:")
            for i, acc in enumerate(other_accounts):
                print(f"{i+1}. Số TK: {acc.account_number} | Chủ TK: {acc.owner_name} | Số dư: {acc.balance:,.0f} VND ({acc.__class__.__name__})")
            
            try:
                acc_idx = int(input(f"Chọn tài khoản đối ứng (1-{len(other_accounts)}): ").strip()) - 1
                if acc_idx < 0 or acc_idx >= len(other_accounts):
                    print("Lựa chọn nằm ngoài phạm vi!")
                    continue
                other_acc = other_accounts[acc_idx]
            except ValueError:
                print("Lựa chọn không hợp lệ!")
                continue

            # Sử dụng các toán tử đã overloading
            print("\n[Đang tiến hành so sánh và gộp số dư...]")
            
            # Toán tử so sánh __lt__
            is_less = current_account < other_acc
            print(f"[Kết quả So sánh (__lt__)]:")
            if is_less:
                print(f"  -> Số dư tài khoản A NHỎ HƠN số dư tài khoản B.")
            else:
                print(f"  -> Số dư tài khoản A LỚN HƠN HOẶC BẰNG số dư tài khoản B.")
            
            # Toán tử cộng __add__
            total_sum = current_account + other_acc
            print(f"[Kết quả Tổng hợp (__add__)]:")
            print(f"  -> Tổng số tiền sở hữu của cả 2 tài khoản là: {total_sum:,.0f} VND.")

            # Trình diễn bẫy dữ liệu 3 (Overloading với kiểu không hợp lệ)
            print("\n[Trình diễn Bẫy 3 - Cộng/So sánh với kiểu dữ liệu không hợp lệ]:")
            try:
                print("Thử cộng tài khoản hiện tại với một chuỗi String '1,000,000'...")
                result = current_account + "1000000"
            except TypeError as e:
                print(f" -> Đã bắt được ngoại lệ TypeError thành công: {e}")

        elif choice == "6":
            if not current_account:
                print("\nHệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            print("\n--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
            print("1. Thanh toán qua VNPay")
            print("2. Thanh toán qua Viettel Money")
            print("3. Kiểm tra cổng lỗi (Để test Bẫy 4)")
            
            gate_choice = input("Chọn cổng thanh toán (1-3): ").strip()
            if gate_choice == "1":
                gateway = VNPayGateway()
            elif gate_choice == "2":
                gateway = ViettelMoneyGateway()
            elif gate_choice == "3":
                gateway = InvalidGateway()
            else:
                print("Lựa chọn không hợp lệ!")
                continue

            try:
                bill_amount = float(input("Nhập số tiền hóa đơn: ").strip())
                # Gọi hàm process_payment dùng Duck Typing
                process_payment(gateway, current_account, bill_amount)
            except ValueError:
                print("Số tiền không hợp lệ!")
            except Exception as e:
                print(f"Thanh toán thất bại: {e}")

        elif choice == "7":
            run_diagnostics()

        elif choice == "8":
            print("\nCảm ơn đã trải nghiệm hệ thống Vietcombank Digibank Pro Simulator!")
            sys.exit(0)
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 8.")


def run_diagnostics():
    """
    Chạy chẩn đoán tự động các bẫy dữ liệu (Edge Cases) theo yêu cầu phần 4.
    """
    print_separator()
    print("--- CHƯƠNG TRÌNH CHẨN ĐOÁN TỰ ĐỘNG CÁC BẪY DỮ LIỆU NÂNG CAO ---")
    print_separator()
    
    # Bẫy 1: Khởi tạo trực tiếp Abstract Base Class
    print("[Bẫy 1]: Khởi tạo lớp trừu tượng BaseAccount trực tiếp...")
    try:
        acc = BaseAccount("1234567890", "TEST OWNER")
        print("  -> THẤT BẠI: Lớp trừu tượng có thể khởi tạo trực tiếp!")
    except TypeError as e:
        print(f"  -> THÀNH CÔNG: Đã ngăn chặn và ném ra TypeError: {e}")

    # Bẫy 2: Vượt quá hạn mức tín dụng âm
    print("\n[Bẫy 2]: Vượt quá hạn mức tín dụng âm ở CreditAccount...")
    try:
        credit_acc = CreditAccount("1111222233", "CREDIT TEST", credit_limit=5000000.0, initial_balance=0.0)
        print(f"  Hạn mức tín dụng: 5,000,000 VND. Số dư ban đầu: 0 VND.")
        print("  Thực hiện rút 6,000,000 VND...")
        credit_acc.withdraw(6000000.0)
        print("  -> THẤT BẠI: Cho phép rút quá hạn mức!")
    except ValueError as e:
        print(f"  -> THÀNH CÔNG: Giao dịch bị từ chối và ném ra ValueError: {e}")

    # Bẫy 3: Sai kiểu dữ liệu khi Overloading
    print("\n[Bẫy 3]: Cộng/So sánh sai kiểu dữ liệu khi Overloading...")
    try:
        test_acc = SavingsAccount("4444555566", "SAVINGS TEST", 0.05, 1000000.0)
        print("  Thực hiện so sánh tài khoản với số nguyên (test_acc < 500000)...")
        res = test_acc < 500000
        # Nếu không ném ra ngoại lệ mà trả về NotImplemented, Python sẽ tự chuyển thành TypeError
        print("  -> THẤT BẠI: Cho phép so sánh mà không báo lỗi!")
    except TypeError as e:
        print(f"  -> THÀNH CÔNG: Đã bắt được TypeError: {e}")

    # Bẫy 4: Sai lệch phương thức trong Duck Typing
    print("\n[Bẫy 4]: Sai lệch phương thức trong Duck Typing...")
    try:
        test_acc = SavingsAccount("4444555566", "SAVINGS TEST", 0.05, 10000000.0)
        invalid_gate = InvalidGateway()
        print("  Thực hiện process_payment với cổng thanh toán không có hàm execute_pay...")
        process_payment(invalid_gate, test_acc, 100000.0)
        print("  -> THẤT BẠI: Cho phép thanh toán qua cổng lỗi!")
    except AttributeError as e:
        print(f"  -> THÀNH CÔNG: Đã bắt được AttributeError và thông báo thành công: {e}")
        
    print_separator()
    print("--- HOÀN THÀNH CHẨN ĐOÁN TỰ ĐỘNG ---")
    print_separator()
    input("\nNhấn Enter để quay lại Menu...")


if __name__ == "__main__":
    main()
