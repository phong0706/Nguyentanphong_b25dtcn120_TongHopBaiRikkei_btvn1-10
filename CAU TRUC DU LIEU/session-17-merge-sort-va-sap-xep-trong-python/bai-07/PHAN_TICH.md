# Phân tích lỗi "Chuyến rẻ nhất"

## 1. Cây chia và các lần trộn (mã hiện tại)
Ký hiệu: số chuyến (giá), ví dụ 101(250) là FT101.

```
[101(250) 108(290) 102(310) 103(250) 110(275) 105(290)]
├── [101 108 102]
│   ├── [101]
│   └── [108 102]
│       ├── [108]
│       └── [102]
└── [103 110 105]
    ├── [103]
    └── [110 105]
        ├── [110]
        └── [105]
```

| Lần | Trộn | Kết quả |
|---|---|---|
| 1 | [108(290)] + [102(310)] | 108, 102 |
| 2 | [101(250)] + [108, 102] | 101, 108, 102 |
| 3 | [110(275)] + [105(290)] | 110, 105 |
| 4 | [103(250)] + [110, 105] | 103, 110, 105 |
| 5 | [101, 108, 102] + [103, 110, 105] | 103, 101, 110, 105, 108, 102 |

## 2. Lần trộn gây lỗi
Lần trộn 5, ngay phép so sánh đầu tiên: `key(FT101) < key(FT103)` là `250 < 250`, tức `False`. Mã đi vào nhánh `else` và lấy FT103 ở bên phải trước. Cũng ở lần này, `290 < 290` là `False` nên FT105 (13:00) đứng trước FT108 (06:30).

## 3. Vì sao `<` làm mất tính ổn định
Ổn định nghĩa là các phần tử có khóa bằng nhau giữ nguyên thứ tự tương đối như trong list vào. Trong vòng trộn, mọi phần tử bên trái đứng trước mọi phần tử bên phải ở list gốc. Vì vậy khi hai khóa bằng nhau phải lấy bên trái (`<=`). Dùng `<` thì lại lấy bên phải.

## 4. Vì sao giá khác nhau thì không lộ lỗi
Khi không có hai khóa bằng nhau, `<` và `<=` luôn cho cùng kết quả.

## 5. `k <= 0`
- `k = -1`: `ranked[:-1]` là mọi chuyến trừ chuyến cuối, nên mã hiện tại trả FT103, FT101, FT110, FT105, FT108.
- `k = 0`: `ranked[:0]` là `[]`, đúng.

Sửa trong `cheapest`: thêm `if k <= 0: return []` trước khi sắp xếp.

## 6. Dùng `sorted` thì sao?
`sorted(trips, key=lambda t: t[1])` vẫn giữ đúng quy định, vì `sorted` của Python được bảo đảm ổn định và list vào đã theo giờ. Đã chạy thử: FT101, FT103, FT110, FT108, FT105, FT102. (Bài yêu cầu không dùng `sorted` trong lời giải.)

## 7. Độ phức tạp
- Thời gian: O(n log n).
- Bộ nhớ phụ: O(n) tại một thời điểm (các lát cắt và list kết quả); độ sâu đệ quy O(log n).

Khi k rất nhỏ và n lớn: giữ một heap tối đa k chuyến tốt nhất theo khóa (giá, vị trí), tốn O(n log k) thời gian và O(k) bộ nhớ. Với k = 3 cũng có thể duyệt 3 lượt, mỗi lượt chọn chuyến rẻ nhất chưa chọn (bằng giá thì giữ chuyến gặp trước), tốn O(n).

## 8. Bộ dữ liệu thử
"Sáu chuyến" là dữ liệu trong kịch bản. Ba chuyến cùng giá: A 05:00, B 07:00, C 09:00, đều 200.

| Bộ | Mong đợi | Kết quả thật |
|---|---|---|
| Sáu chuyến, k = 0 | `[]` | `[]` |
| Sáu chuyến, k = 10 | FT101, FT103, FT110, FT108, FT105, FT102 | giống mong đợi |
| List rỗng, k = 3 | `[]` | `[]` |
| Ba chuyến cùng giá, k = 3 | A, B, C | A, B, C |

Cả bốn bộ đều không làm đổi list vào.