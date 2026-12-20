# Phản biện mã do AI viết: bảng số xe theo khu vực

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (chuỗi thao tác) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (ZoneTable / DictZoneTable) |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

### Chạy tay lỗi 1

| Thao tác | Các ô | _size | _capacity |
|---|---|---|---|
| | | | |

### Chạy tay lỗi 2

### Chạy tay lỗi 3

## 3. Đánh giá lời giải thích của AI

| Câu của AI | Đúng / Sai | Vì sao |
|---|---|---|
| Bảng tự gấp đôi nên thao tác luôn O(1) | | |
| for ... else chỉ thêm cặp khi không tìm thấy khóa | | |
| Mọi trường hợp đã được kiểm tra bằng test | | |

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Hàm băm _index | | |
| Vòng for ... else trong put | | |
| get trả None | | |
| Thứ tự lệnh trong _resize | | |
| Ba test đi kèm | | |

## 5. Giải pháp thứ hai

Ý tưởng:

| Tiêu chí | ZoneTable (đã sửa) | DictZoneTable |
|---|---|---|
| Thời gian (trung bình / xấu nhất) | | |
| Bộ nhớ phụ | | |
| Thời gian đo (100.000 lệnh) | | |
| Dễ đọc, dễ bảo trì | | |
| Phù hợp với hệ thống điều phối | | |

Phiên bản Python và máy đo:

Giải pháp chọn và lý do:
