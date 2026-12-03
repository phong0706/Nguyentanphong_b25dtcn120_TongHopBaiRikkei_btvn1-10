# PHÂN TÍCH LỖI - BÀI 1: TÍNH ĐIỂM THƯỞNG CHUỖI NGÀY ĐIỂM DANH

## 1. Ba câu hỏi kiểm tra cho `streak_points(n)` ở mã hiện tại

1. **Trường hợp cơ sở trả đúng chưa?**
   - **Sai** ở nhánh điều kiện `if n == 1: return 0`. Với đầu vào hợp lệ nhỏ nhất là `n = 0` (chưa điểm danh ngày nào), tổng điểm thưởng phải là `0`, còn `n = 1` (ngày thứ 1) phải được `100` điểm (không phải `0`).
2. **Từ kết quả của bài toán nhỏ hơn, phần ghép ra kết quả lớn đúng chưa?**
   - **Sai** ở dòng `return streak_points(n - 1) + n`. Quy định điểm của ngày thứ `k` là `100 * k` điểm, không phải `k` điểm.
3. **Mỗi lần gọi có tiến về trường hợp cơ sở không?**
   - Có tiến về `0` khi `n > 0` (`n - 1`), nhưng vì trường hợp cơ sở đặt sai (`n == 1`) nên với `n = 0`, hàm giảm dần về số âm (`-1, -2, ...`) và không bao giờ dừng.

---

## 2. Chạy tay `streak_points(3)` của mã hiện tại

- Gọi `streak_points(3)` -> gọi `streak_points(2)`
  - Gọi `streak_points(2)` -> gọi `streak_points(1)`
    - Gọi `streak_points(1)` -> chạm `if n == 1:` -> trả về `0`
  - Quay lên tại `n = 2`: `0 + 2 = 2` -> trả về `2`
- Quay lên tại `n = 3`: `2 + 3 = 5` -> trả về `5`

**Vì sao ra `5`?** Vì trường hợp cơ sở trả `0` thay vì `100` (thiếu `100`), và mỗi bước cộng thêm `n` thay vì `100 * n` (ngày 2 cộng `2` thay vì `200`, ngày 3 cộng `3` thay vì `300`, nên tổng thiếu `98 + 297 = 395` so với `600`).

---

## 3. Phân tích `streak_points(0)` và cách sửa trường hợp cơ sở

- **Lời gọi tiếp theo khi gọi `streak_points(0)`:** `streak_points(-1)` (do `0 != 1`, chạy xuống `streak_points(n - 1)`).
- **Vì sao không bao giờ gặp trường hợp cơ sở?** Điều kiện dừng chỉ kiểm tra `n == 1`, trong khi `n` đi theo hướng giảm dần `0 -> -1 -> -2 -> ...` nên không bao giờ chạm tới `1`, dẫn đến `RecursionError`.
- **Cách sửa trường hợp cơ sở:** Đổi điều kiện cơ sở thành `if n <= 0: return 0` (hoặc `if n == 0: return 0` với đầu vào số nguyên không âm).

---

## 4. Phần ghép `+ n` sai ở đâu và cách viết lại

- **Điểm sai:** Cộng thêm `n` (số ngày thứ `n`) thay vì cộng điểm thưởng của ngày thứ `n` là `100 * n`.
- **Phần ghép đúng:**
  ```python
  return streak_points(n - 1) + 100 * n