# Phân tích và thiết kế: thu nhỏ bộ dữ liệu sai theo hai chiều

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `shrink_list` | `data` (list int), `fails` (callable) | List mới sau khi loại bỏ phần tử đầu tiên làm hàm `fails` vẫn trả về True | Trả về bản sao nguyên gốc nếu không thu nhỏ được |
| `shrink_values` | `data` (list int), `fails` (callable) | List mới sau khi giảm giá trị phần tử theo chiến lược thử | Trả về list nguyên gốc hoặc các giá trị không âm nhỏ nhất lộ lỗi |
| `minimal_case` | `data` (list int), `fails` (callable) | List tối giản sau khi lặp thu nhỏ danh sách và giá trị | `None` nếu dữ liệu ban đầu không lộ lỗi |
| `explain` | `data` (list int), `fails` (callable) | Chuỗi định dạng kết quả thu nhỏ hoặc thông báo không lộ lỗi | Chuỗi thông báo không lộ lỗi |

## 2. Giải thuật shrink_values và lưu đồ
- Duyệt qua từng phần tử từ trái sang phải.
- Tại mỗi vị trí, thử lần lượt giảm giá trị về `0`, `1`, `giá trị // 2`, và `giá trị - 1`.
- Nếu ứng viên nào làm hàm `fails` trả về True, cập nhật ngay và tiếp tục tối ưu tiếp tại vị trí đó cho đến khi không giảm được nữa.

## 3. Chạy tay minimal_case([200, 30, 100, 90], counter_overflow)

| Bước | Việc thử | Bộ thử | Còn lộ lỗi? | Bộ hiện có |
|---|---|---|---|---|
| 1 | Bỏ phần tử thứ 2 (30) | `[200, 100, 90]` | Có (`sum > 255`) | `[200, 100, 90]` |
| 2 | Bỏ tiếp phần tử thứ 2 (100) | `[200, 90]` | Có (`290 > 255`) | `[200, 90]` |
| 3 | Giảm giá trị 200 | `[166, 90]` | Có (`256 > 255`) | `[166, 90]` |

## 4. Bộ nhỏ nhất nói gì về lỗi
Bộ nhỏ nhất giúp khoanh vùng chính xác ngưỡng giới hạn gây ra lỗi tràn hoặc sai logic tính toán, loại bỏ các yếu tố nhiễu trong dữ liệu lớn.

## 5. Số lần gọi fails
Số lần gọi hàm kiểm tra `fails` được tối ưu hóa bằng cách dừng ngay khi tìm thấy ứng viên thỏa mãn ở mỗi bước thử.