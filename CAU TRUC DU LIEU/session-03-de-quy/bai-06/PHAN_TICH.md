# PHÂN TÍCH LỖI - BÀI 6: TÌM GIAO DỊCH LỚN NHẤT THÁNG TRÊN VÍ MOMO

## 1. Vì sao `largest([])` gây `IndexError` và cách sửa trường hợp cơ sở

- **Nguyên nhân gây `IndexError`:** Ở mã cũ, điều kiện dừng chỉ có `if len(transactions) == 1: return transactions[0]`. Khi gọi `largest([])` (`len == 0`), hàm không vào nhánh cơ sở mà chạy xuống `if transactions[0] > largest(transactions[1:]):`. Việc truy cập `transactions[0]` trên danh sách rỗng làm phát sinh `IndexError: list index out of range`.
- **Cách sửa trường hợp cơ sở:** Xử lý danh sách rỗng trước bằng `if not transactions: return None` (hoặc `if len(transactions) == 0: return None`), sau đó giữ trường hợp danh sách một phần tử `if len(transactions) == 1: return transactions[0]`. Nhờ vậy danh sách rỗng trả về `None` và danh sách một phần tử vẫn trả về phần tử duy nhất đó.

---

## 2. Cây lời gọi với `[1, 2, 3]` (tăng dần) và `[3, 2, 1]` (giảm dần) ở mã cũ

Ở mã cũ, mỗi lần gọi trên list độ dài `m >= 2` đều gọi đệ quy **2 lần** trên `transactions[1:]` (độ dài `m - 1`), sau đó quay lại đánh giá phần ghép.

### Danh sách tăng dần `[1, 2, 3]`

```text
largest([1, 2, 3])
├── nhánh trái: largest([2, 3])
│   ├── nhánh trái: largest([3]) -> trả 3
│   └── nhánh phải: largest([3]) -> trả 3
└── nhánh phải: largest([2, 3])
    ├── nhánh trái: largest([3]) -> trả 3
    └── nhánh phải: largest([3]) -> trả 3