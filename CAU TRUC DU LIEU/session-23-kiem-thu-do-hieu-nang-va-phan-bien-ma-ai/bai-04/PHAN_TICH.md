# Phân tích lỗi: công cụ đọc tỉ lệ khi n gấp đôi

## 1. Tính tay ratios của bảng quét tuần tự

| Dòng | Mã hiện tại (phép chia, kết quả) | Theo đặc tả (phép chia, kết quả) |
|---|---|---|
| 2.000 | `rows[1][1] / rows[0][1]` = `0.041 / 0.020` = 2.05 | `rows[1][1] / rows[0][1]` = `0.041 / 0.020` = 2.05 |
| 4.000 | `rows[2][1] / rows[0][1]` = `0.080 / 0.020` = 4.0 | `rows[2][1] / rows[1][1]` = `0.080 / 0.041` = 1.95 |
| 8.000 | `rows[3][1] / rows[0][1]` = `0.163 / 0.020` = 8.15 | `rows[3][1] / rows[2][1]` = `0.163 / 0.080` = 2.037 |

## 2. Vì sao tỉ lệ tăng dần 2, 4, 8
Mã hiện tại luôn chia thời gian của mọi dòng cho dòng đầu tiên (`rows[0][1]`). Vì quy mô dữ liệu $n$ gấp đôi sau mỗi dòng (1000, 2000, 4000, 8000) và hàm quét tuần tự có độ phức tạp tuyến tính $O(n)$, thời gian chạy tăng gấp đôi khi $n$ gấp đôi. Do đó, so với dòng gốc 1000, thời gian của các dòng 2000, 4000, 8000 lần lượt gấp 2, 4, và 8 lần.

## 3. Lỗi thứ tự hai ngưỡng trong guess
Trong hàm `guess(ratio)` hiện tại, câu lệnh kiểm tra đầu tiên là `if ratio < 3:`. Khi truyền vào `ratio = 1.0`, điều kiện `1.0 < 3` thỏa mãn ngay lập tức và hàm trả về `"O(n) hoặc O(n log n)"`. Nhánh `if ratio < 1.5:` nằm bên dưới nên không bao giờ được kiểm tra tới. Thứ tự đúng phải kiểm tra từ nhỏ đến lớn (`< 1.5`, sau đó `< 3`, cuối cùng là `>= 3`).

## 4. Bảng một dòng
Khi bảng chỉ có một dòng (`len(rows) == 1`), vòng lặp trong hàm `ratios` trả về list rỗng `[]`. Khi sang hàm `verdict`, `values = []` dẫn đến `values[-1]` gây lỗi `IndexError: list index out of range`. Sau khi sửa, `verdict` sẽ kiểm tra nếu `not values` thì trả về `"chưa đủ số đo (cần ít nhất 2 kích thước)"`.

## 5. Bảng so từng cặp
Với bảng so từng cặp, mặc dù hàm `ratios` cũ tính sai (chia mọi dòng cho dòng đầu), tỉ lệ cuối cùng vẫn rất lớn (trên 3.0), do đó hàm `guess` vẫn phân loại đúng là $O(n^2)$. Tuy nhiên, các tỉ lệ ở giữa bị bóp méo thành các giá trị 16.4 và 66.1 thay vì quanh 4.0.

## 6. Vì sao nhận định theo tỉ lệ cuối
Kích thước dữ liệu lớn nhất (tỉ lệ cuối) phản ánh đúng xu hướng tiệm cận của thuật toán khi $n$ tiến đến vô cùng và ít bị nhiễu do chi phí khởi tạo (overhead) ở các kích thước nhỏ. 
Ví dụ bảng số đo: `[(1, 10.0), (2, 12.0), (4, 24.0)]`. Tỉ lệ dòng đầu là $12.0 / 10.0 = 1.2$ ($O(1)$ hoặc $O(\log n)$), nhưng tỉ lệ dòng cuối là $24.0 / 12.0 = 2.0$ ($O(n)$). Nếu kết luận theo tỉ lệ cuối, ta nhận định đúng thuật toán là $O(n)$.

## 7. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` | `chưa đủ số đo (cần ít nhất 2 kích thước)` | `chưa đủ số đo (cần ít nhất 2 kích thước)` |
| `[(1000, 3.2)]` | `chưa đủ số đo (cần ít nhất 2 kích thước)` | `chưa đủ số đo (cần ít nhất 2 kích thước)` |
| `[(1, 1.0), (2, 1.5)]` | `tỉ lệ [1.5] → O(n) hoặc O(n log n)` | `tỉ lệ [1.5] → O(n) hoặc O(n log n)` |
| `[(1, 1.0), (2, 3.0)]` | `tỉ lệ [3.0] → O(n²)` | `tỉ lệ [3.0] → O(n²)` |
| `[(1, 2.0), (2, 1.8)]` | `tỉ lệ [0.9] → O(1) hoặc O(log n)` | `tỉ lệ [0.9] → O(1) hoặc O(log n)` |
