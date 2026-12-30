# Phân tích lỗi: công cụ thu nhỏ bộ dữ liệu sai

## 1. Chạy tay mã hiện tại trên `[120, 85, 120, 60, 85, 300]`

| k | data trước khi bỏ | smaller | fails(smaller) | data sau đó |
|---|---|---|---|---|
| 0 | `[120, 85, 120, 60, 85, 300]` | `[85, 120, 60, 85, 300]` | True | `[85, 120, 60, 85, 300]` |
| 1 | `[85, 120, 60, 85, 300]` | `[85, 60, 85, 300]` | True | `[85, 60, 85, 300]` |
| 2 | `[85, 60, 85, 300]` | `[85, 60, 300]` | False | `[85, 60, 300]` |
| 3 | `[85, 60, 300]` | `[85, 60, 85]` | True | `[85, 60, 85]` |
| 4 | `[85, 60, 85]` | `[85, 60]` | False | `[85, 60]` |
| 5 | `[85, 60]` | `[85]` | False | `[85, 60]` |

## 2. Phần tử bị bỏ sót
Khi `data` bị thay đổi thành bản ngắn hơn ngay tại vòng lặp `k`, vòng lặp `for` tiếp tục tăng `k` lên giá trị kế tiếp, dẫn đến việc bỏ qua các vị trí mới chuyển dịch về trái hoặc không quay lại kiểm tra từ đầu danh sách mới theo yêu cầu nghiệp vụ ("bản ngắn hơn vẫn lộ lỗi thì giữ và **quay lại từ đầu**").

## 3. Vì sao không báo lỗi chỉ số
Khi `data` ngắn dần xuống còn 3 phần tử (ví dụ `[85, 60, 85]`), vòng lặp cũ vẫn chạy theo `range` của độ dài dữ liệu ban đầu hoặc kết thúc, và khi `k` vượt quá độ dài hiện tại, Python cắt lát (`data[:k] + data[k+1:]`) vẫn an toàn không báo lỗi `IndexError` (cắt lát ngoài biên trả về danh sách rỗng hoặc danh sách ngắn hơn), nhưng không duyệt đúng thuật toán thu nhỏ tối thiểu.

## 4. Chạy tay giải thuật đúng
| Lượt | Bỏ phần tử nào | Bộ còn lại |
|---|---|---|
| 1 | Bỏ 120 (idx 0) | `[85, 120, 60, 85, 300]` (vẫn lỗi -> reset về đầu) |
| 2 | Bỏ 85 (idx 0) | `[120, 60, 85, 300]` (vẫn lỗi -> reset về đầu) |
| 3 | Bỏ 120 (idx 0) | `[60, 85, 300]` (vẫn lỗi -> reset về đầu) |
| 4 | Bỏ 60 (idx 0) | `[85, 300]` (hết lỗi) |
| ... | Tiếp tục thử loại bỏ cho đến khi đạt bộ nhỏ nhất | `[85, 85]` |

## 5. Bộ nhỏ nhất nói gì về lỗi của revenue_fast
Bộ nhỏ nhất `[85, 85]` có hai phần tử trùng giá trị `85`. Hàm `revenue_fast` dùng `sum(set(amounts))` nên với `[85, 85]` thì `set` chỉ giữ một số `85` (tổng = 85), trong khi `revenue_brute` tính tổng là `85 + 85 = 170`. Điều này chỉ ra lỗi cốt lõi của `revenue_fast`: hàm bị sai khi danh sách có các phần tử trùng lặp giá trị vì `set` loại bỏ các giá trị trùng nhau. Ca `[0, 40, 0]` cũng có số `0` trùng lặp, nhưng tại sao không làm lộ lỗi? Do `sum(set([0, 40, 0])) = 0 + 40 = 40`, trong khi `revenue_brute` cũng tính `0 + 40 + 0 = 40`, nên hai kết quả trùng nhau và không làm lộ lỗi.

## 6. Không sửa list của người gọi
Để tránh làm thay đổi danh sách gốc (`data`) được truyền vào từ bên ngoài, hàm `shrink` cần làm việc trên một bản sao (copy) của danh sách (ví dụ `data = list(data)` hoặc `data[:]`) trước khi tiến hành thu nhỏ.

## 7. Số lần gọi fails
Với danh sách có $n$ phần tử, trong trường hợp xấu nhất, mỗi lượt loại bỏ một phần tử cần duyệt tối đa $n$ lần, và số lượt lặp lại tối đa là $n$. Do đó số lần gọi hàm `fails` là khoảng $O(n^2)$.

## 8. Bộ dữ liệu thử

| Dữ liệu và điều kiện | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[70, 70]` (bộ đã nhỏ nhất) | `[70, 70]` | `[70, 70]` |
| `[10, 20, 30]` (không lộ lỗi) | `[10, 20, 30]: bộ này không làm lộ lỗi` | `[10, 20, 30]: bộ này không làm lộ lỗi` |
| `[]` (list rỗng) | `[]: bộ này không làm lộ lỗi` | `[]: bộ này không làm lộ lỗi` |
| `[9, 1, 1, 9]`, điều kiện sum >= 10 | `[1, 9]` | `[1, 9]` |
| `[1, 7, 2, 7, 3]`, điều kiện có số 7 | `[7]` | `[7]` |