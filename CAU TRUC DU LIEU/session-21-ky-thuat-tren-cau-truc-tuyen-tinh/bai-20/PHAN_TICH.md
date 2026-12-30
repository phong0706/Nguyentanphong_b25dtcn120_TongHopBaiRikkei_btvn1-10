# Phân tích và thiết kế: cảnh báo khoảng giờ cao điểm đặt phòng

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_sums` | | | |
| `hot_windows` | | | |
| `merge_alerts` | | | |
| `alert_report` | | | |

## 2. Thiết kế window_sums và merge_alerts (các bước, lưu đồ)

## 3. Chạy tay merge_alerts([8, 9, 10, 18, 19], 3)

| Cửa sổ đang xét (giờ đầu – giờ cuối) | Khoảng cuối hiện có | Gộp hay mở khoảng mới | Danh sách khoảng sau bước |
|---|---|---|---|
| | | | |

Điều kiện gộp và vì sao có "+ 1":

## 4. Big-O và số phép tính (n = 24, k = 3)

| Cách | Thời gian | Số phép cộng trừ |
|---|---|---|
| Cộng lại từng cửa sổ | | |
| Cửa sổ trượt | | |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| | | |

## 6. Nghiên cứu mở rộng (phiên bản Python, máy đo: )

Vì sao 0.1 + 0.2 khác 0.3; math.fsum làm gì:

| Cách | Lệch lớn nhất | Lệch ở cửa sổ cuối | Thời gian (ms) |
|---|---|---|---|
| Trượt trên số thực | | | |
| Đổi sang số nguyên rồi trượt | | | |
| Tính lại bằng fsum (chuẩn) | 0 | 0 | |

Kết luận gửi nhóm tài chính:

Nguồn đã đọc:
