# Sơ Đồ Thiết Kế & Báo Cáo Kỹ Thuật
## Vietcombank Digibank Simulator Pro

---

## 1. Sơ Đồ Kiến Trúc Hệ Thống (Class Hierarchy Diagram)

Dưới đây là sơ đồ kế thừa và quan hệ giữa các lớp trong hệ thống quản lý tài khoản:

```mermaid
classDiagram
    class ABC {
        <<abstract>>
    }
    class BaseAccount {
        <<abstract>>
        +bank_name: str = "Vietcombank"
        -__balance: float
        +balance: float
        +owner_name: str
        +deposit(amount)*
        +withdraw(amount)*
        +__add__(other)
        +__lt__(other)
        +validate_account_number(num)$
        +update_bank_name(name)@
    }
    class SavingsAccount {
        +interest_rate: float
        +deposit(amount)
        +withdraw(amount)
        +apply_interest()
    }
    class CreditAccount {
        +credit_limit: float
        +withdraw(amount)
    }
    class DigitalPremiumMixin {
        +cashback_reward(amount)
    }
    class HybridAccount {
        +deposit(amount)
    }

    ABC <|-- BaseAccount
    BaseAccount <|-- SavingsAccount
    BaseAccount <|-- CreditAccount
    SavingsAccount <|-- HybridAccount
    DigitalPremiumMixin <|-- HybridAccount
```

---

## 2. Báo Cáo Kỹ Thuật (Technical Report)

### 2.1. Tìm kiếm phương thức & Thứ tự phân giải MRO (Method Resolution Order)

Trong Python, đa kế thừa (Multiple Inheritance) được giải quyết thông qua thuật toán **C3 Linearization** để tạo ra một danh sách thứ tự gọi là **MRO (Method Resolution Order)**. Đối với lớp `HybridAccount`, nó kế thừa từ `SavingsAccount` và `DigitalPremiumMixin`:

```python
class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    pass
```

Thứ tự tìm kiếm phương thức của `HybridAccount` sẽ là:
1. **`HybridAccount`**: Tìm kiếm trước tiên.
2. **`SavingsAccount`**: Vì là lớp cơ sở đầu tiên được liệt kê.
3. **`BaseAccount`**: Lớp cha trực tiếp của `SavingsAccount`.
4. **`abc.ABC`**: Lớp cha của `BaseAccount`.
5. **`DigitalPremiumMixin`**: Lớp cơ sở thứ hai được liệt kê, không kế thừa từ `BaseAccount`.
6. **`object`**: Lớp cơ sở cao nhất của mọi đối tượng trong Python.

#### Ý nghĩa thực tiễn của MRO:
- Khi một phương thức (ví dụ: `deposit` hoặc `withdraw`) được gọi trên đối tượng `HybridAccount`, Python sẽ duyệt qua danh sách MRO này từ trái sang phải.
- Trình tự này đảm bảo rằng các phương thức chuyên biệt trong `SavingsAccount` sẽ che khuất (override) các định nghĩa trừu tượng hoặc chung chung trong `BaseAccount`.
- Nhờ có cơ chế `super()`, việc gọi các lớp cha tiếp theo trong MRO được thực hiện một cách nhất quán mà không bị trùng lặp hoặc bỏ sót.

---

### 2.2. Linh hoạt hóa cổng thanh toán qua Duck Typing

**Duck Typing** là một triết lý thiết kế trong các ngôn ngữ lập trình động (như Python), nơi kiểu của một đối tượng được quyết định bởi các phương thức và thuộc tính mà nó định nghĩa, thay vì việc kế thừa tường minh từ một lớp hoặc giao diện (interface) nào đó.
> *"If it walks like a duck and quacks like a duck, it's a duck."*

Trong hệ thống của chúng ta, hàm thanh toán hóa đơn toàn cục được định nghĩa như sau:

```python
def process_payment(payment_gateway, account, amount):
    try:
        # Thực hiện thanh toán mà không quan tâm payment_gateway thuộc class nào
        return payment_gateway.execute_pay(account, amount)
    except AttributeError:
        raise AttributeError("Cổng thanh toán không hợp lệ hoặc chưa được tích hợp")
```

#### Ưu điểm vượt trội của Duck Typing trong việc mở rộng hệ thống:
1. **Không có sự phụ thuộc cứng (Decoupling)**: Lớp tài khoản (`BaseAccount` và các subclass) hoàn toàn không cần biết gì về các cổng thanh toán. Cổng thanh toán cũng không cần kế thừa từ bất kỳ lớp `Gateway` chung nào hay đăng ký với hệ thống.
2. **Tuân thủ nguyên lý Open-Closed Principle (SOLID)**:
   - Hệ thống được **mở để mở rộng (open for extension)**: Để tích hợp thêm hàng trăm cổng thanh toán mới (ví dụ: `MomoGateway`, `ZaloPayGateway`, `PaypalGateway`), chúng ta chỉ cần tạo một lớp mới có phương thức `execute_pay(account, amount)`.
   - Hệ thống được **đóng để sửa đổi (closed for modification)**: Chúng ta hoàn toàn không cần chỉnh sửa bất kỳ dòng mã nào trong lớp tài khoản gốc hay hàm `process_payment`.
3. **Dễ dàng Test & Mocking**: Trong kiểm thử tự động, chúng ta có thể dễ dàng tạo ra một đối tượng mock đơn giản có phương thức `execute_pay` để kiểm tra hoạt động của hàm `process_payment` mà không cần cấu hình các cổng thanh toán phức tạp.
