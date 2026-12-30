# Phân tích lỗi: công cụ đọc tỉ lệ khi n gấp đôi

## 1. Tính tay ratios của bảng quét tuần tự

| Dòng | Mã hiện tại (phép chia, kết quả) | Theo đặc tả (phép chia, kết quả) |
|---|---|---|
| 2.000 | 0.041 / 0.020 = 2.05 | 0.041 / 0.020 = 2.05 |
| 4.000 | 0.080 / 0.020 = 4.0 | 0.080 / 0.041 = 1.95 |
| 8.000 | 0.163 / 0.020 = 8.15 | 0.163 / 0.080 = 2.037 |

## 2. Vì sao tỉ lệ tăng dần 2, 4, 8
Vì mã hiện tại luôn lấy thời gian của mọi kích thước chia cho thời gian của **dòng đầu tiên** (`rows[0][1]`) thay vì dòng ngay trước đó (`rows[k-1][1]`). Khi kích thước $n$ gấp đôi qua các bước, thời gian chạy của hàm $O(n)$ cũng tăng gấp đôi so với dòng liền trước, nhưng so với dòng đầu thì nó tăng gấp 2, gấp 4, gấp 8 lần.

## 3. Lỗi thứ tự hai ngưỡng trong guess
Trong mã cũ của `guess(ratio)`, điều kiện `if ratio < 3:` được kiểm tra trước. Khi truyền `ratio = 1.0`, nó đã thỏa mãn `1.0 < 3` nên trả về ngay `"O(n) hoặc O(n log n)"`. Do đó, nhánh `if ratio < 1.5:` nằm bên dưới không bao giờ có cơ hội được thực thi.

## 4. Bảng một dòng
Bảng một dòng có `len(rows) == 1`, dẫn đến `ratios(rows)` trả về list rỗng `[]`. Khi gọi `values[-1]` trong `verdict`, Python cố lấy phần tử cuối của list rỗng và gây ra ngoại lệ `IndexError`. Sau khi sửa, nếu `len(rows) < 2`, `verdict` sẽ trả về chuỗi thông báo `"chưa đủ số đo (cần ít nhất 2 kích thước)"`.

## 5. Bảng so từng cặp
Với bảng so từng cặp $O(n^2)$, thời gian tăng gấp 4 lần khi $n$ gấp đôi. Cả cách chia sai (cho dòng đầu) lẫn cách chia đúng (cho dòng liền trước) đều cho ra tỉ lệ quanh 4.0, do đó kết luận cuối cùng không đổi (đều là $O(n^2)$).

## 6. Vì sao nhận định theo tỉ lệ cuối
Các số đo ở kích thước nhỏ thường bị nhiễu do thời gian thực thi quá nhỏ, khởi động môi trường hoặc tác vụ nền của hệ điều hành. Kích thước lớn nhất (tỉ lệ cuối cùng) ổn định và phản ánh chính xác nhất độ phức tạp thực tế của thuật toán.

## 7. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` | `chưa đủ số đo (cần ít nhất 2 kích thước)` | `chưa đủ số đo (cần ít nhất 2 kích thước)` |
| `[(1000, 1.0)]` | `chưa đủ số đo (cần ít nhất 2 kích thước)` | `chưa đủ số đo (cần ít nhất 2 kích thước)` |
| `[(1, 1.0), (2, 1.5)]` | `tỉ lệ [1.5] → O(n) hoặc O(n log n)` | `tỉ lệ [1.5] → O(n) hoặc O(n log n)` |
| `[(1, 1.0), (2, 3.0)]` | `tỉ lệ [3.0] → O(n²)` | `tỉ lệ [3.0] → O(n²)` |
| `[(1, 2.0), (2, 1.8)]` | `tỉ lệ [0.9] → O(1) hoặc O(log n)` | `tỉ lệ [0.9] → O(1) hoặc O(log n)` |
