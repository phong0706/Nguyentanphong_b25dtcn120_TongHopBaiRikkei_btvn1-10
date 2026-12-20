# Phân tích lỗi DriverIndex

## 1. Chạy tay 13 lệnh put với mã gốc

Mã gốc dùng `//` nên `load_factor()` là số nguyên. Điều kiện `>= 0.75` khi đó chỉ đúng khi `_size >= _capacity`.

| put | size | cap | load (//) | ghi chú |
|---|---|---|---|---|
| 1 đến 7 | 1 đến 7 | 8 | 0 | chưa mở rộng |
| 8 | 8 | 8 | 1 | **gọi _resize** (cap 8 → 16) |
| (trong _resize) | 9 đến 16 | 16 | 0 đến 1 | `put` băm lại; lúc size = 16 gọi **_resize lồng** (cap 16 → 32) |
| (trong _resize lồng) | 17 đến 24 | 32 | 0 | băm lại 8 cặp |
| 9 đến 13 | 25 đến 29 | 32 | 0 | không mở rộng |

Kết quả cuối: 32 ô, size 29, load 0. Khớp với kết quả đề bài đã báo.

## 2. Vì sao load_factor chỉ trả 0 hoặc 1

Phép `//` là chia lấy phần nguyên. Với size dưới 2 × capacity, `size // capacity` chỉ có thể là 0 hoặc 1. Dữ liệu kịch bản có size tối đa 29 và capacity 8, 16, 32, nên kết quả chỉ là 0 hoặc 1. Với điều kiện `>= 0.75`, lần mở rộng đầu tiên xảy ra ở **tài xế thứ 8**, chứ không phải thứ 7 như đặc tả.

## 3. Trong _resize của mã gốc, put làm gì với _size

Mỗi lệnh `self.put(...)` trong `_resize` không tìm thấy khóa (vì bảng mới rỗng) nên thêm cặp rồi `self._size += 1`. Như vậy `_size` tăng thêm một lần cho mỗi cặp được băm lại, trong khi số cặp thực tế không đổi.

Sau lần mở rộng đầu tiên, `_size` là **24** (thay vì 8). Chuỗi gọi:

```
put(tài xế 8)                       size 8,  cap 8,  load 1 >= 0.75
  _resize()                         cap 8 -> 16
    put(k1) ... put(k7)             size 9 ... 15
    put(k8)                         size 16, load 1 >= 0.75
      _resize()                     cap 16 -> 32  (lồng nhau)
        put(k1) ... put(k8)         size 17 ... 24
      (kết thúc lồng)
    (kết thúc vòng lặp ngoài)
```

## 4. Chỉ sửa // thành / (giữ _resize gọi put)

Kịch bản kết quả: sau 6 tài xế cap 32, size 18; sau 7 tài xế cap 32, size 19; sau 13 tài xế cap 64, size 37. Với 1.000 tài xế: cap 4096, size 2536.

Tra cứu vẫn đúng 13/13 nên lỗi không lộ ra khi chỉ nhìn kết quả tra cứu. Lỗi còn lại là `_size` bị đếm thừa do `put` trong `_resize`, dẫn tới mở rộng sớm và lồng nhau, bảng phình quá mức.

## 5. Điều kiện > 0.75 và >= 0.75 (sau khi sửa)

Với `>=`, bảng 8 ô mở rộng ở tài xế thứ **6** (6/8 = 0.75). Với `>` (đặc tả), mở rộng ở tài xế thứ **7** (7/8 = 0.875).

Với 1.000 tài xế, cả hai điều kiện đều cho **2048 ô**, size 1000, hệ số tải 0.488. Số ô cuối bằng nhau, nhưng thời điểm mở rộng khác nhau.

## 6. Sau khi sửa, với 100 tài xế

Bảng mở rộng **5 lần**, tại tài xế thứ 7, 13, 25, 49, 97 (cap 8 → 16 → 32 → 64 → 128 → 256). Tổng số cặp được băm lại là 7 + 13 + 25 + 49 + 97 = **191**.

## 7. Bộ dữ liệu thử và kết quả mong đợi

| Bộ dữ liệu | Kết quả mong đợi |
|---|---|
| 6 tài xế | cap 8, size 6, load 0.75, chưa mở rộng |
| 7 tài xế | cap 16, size 7, load 0.4375 |
| Cập nhật tên 20 lần một tài xế | size 1, cap 8, không mở rộng, tên là lần cập nhật cuối |
| 100 tài xế | cap 256, size 100, mọi `get` đúng, mọi cặp nằm đúng ô `_index` |
| Tra mã không có (TX9999) | trả về `None` |

## 8. Vì sao gấp đôi thay vì cộng thêm 8 ô

Gấp đôi làm tổng số lần băm lại là cấp số nhân, nên chi phí trung bình mỗi lần thêm là O(1). Với 1.000 tài xế, gấp đôi mở rộng **8 lần** và băm lại khoảng **1.538 cặp** (xấp xỉ 1,5 lần số cặp).

Cộng 8 ô cố định mở rộng khoảng **166 lần** và băm lại khoảng **83.000 cặp** (ước lượng bằng mô phỏng). Mỗi lần mở rộng đều phải băm lại gần như toàn bộ bảng, nên tổng chi phí tăng gần bậc hai theo số tài xế.