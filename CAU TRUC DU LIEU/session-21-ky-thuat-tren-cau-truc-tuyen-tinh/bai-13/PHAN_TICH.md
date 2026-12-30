# Phân tích và thiết kế: lọc lượt bấm lặp khi đặt phòng

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `first_repeat_brute` | | | |
| `first_repeat` | | | |
| `repeats_within` | | | |
| `clean` | | | |

## 2. Giải pháp 1: vét cạn (các bước, chạy tay k = 2)

## 3. Giải pháp 2: từ điển khóa → vị trí gần nhất (các bước, chạy tay k = 2)

| j | Khóa | last_seen[khóa] trước khi xét | j - vị trí | Bấm lặp? |
|---|---|---|---|---|
| | | | | |

## 4. Phần việc lặp thừa; vì sao luôn cập nhật vị trí

## 5. Bảng so sánh

| Tiêu chí | Vét cạn | Từ điển |
|---|---|---|
| Thời gian | | |
| Bộ nhớ phụ | | |
| Dễ đọc | | |
| Dễ kiểm thử | | |
| Phù hợp 200.000 bản ghi | | |

Lựa chọn và lý do:

## 6. Bộ dữ liệu thử

| Đầu vào | Mong đợi | Vét cạn | Từ điển |
|---|---|---|---|
| | | | |
