# PHÂN TÍCH, THIẾT KẾ VÀ NGHIÊN CỨU MỞ RỘNG — BÀI 19

## 1. Input / Output của từng hàm (trường hợp thường và các bẫy)

Giả sử `orders` là danh sách (list) gồm $n$ phần tử, mỗi phần tử là một `dict` dạng `{"code": "DH1004", "buyer": "chi.le", "status": "Đang giao"}`, và `orders` **không bị sửa đổi**.

### `find_order(orders, code)`
- **Input:** `orders` (`list[dict]`), `code` (`str` — chuẩn hóa chữ hoa khi so khớp).
- **Output thường:** `(position, checked)` với `position` là vị trí tính từ `1` (nếu tìm thấy) và `checked` là số đơn đã xét.
- **Bẫy 1 (Gõ vội / chữ thường):** `code = "dh1004"` $\rightarrow$ chuẩn hóa thành `"DH1004"`, khớp bình thường.
- **Bẫy 3 (Không có kết quả):** Trả về `(None, len(orders))` (ví dụ `(None, 6)` nếu danh sách có `6` đơn).
- **Bẫy 5 (200.000 đơn):** Dừng ngay khi tìm thấy; trường hợp xấu nhất xét tối đa `200.000` đơn.

### `count_status(orders, status)`
- **Input:** `orders` (`list[dict]`), `status` (`str` — so sánh không phân biệt hoa thường).
- **Output thường:** Số nguyên `int` đếm số đơn có `status` khớp (không phân biệt chữ hoa/thường).
- **Bẫy 1 (Gõ vội):** `"Đang giao"` khớp với `"đang giao"` hoặc `"ĐANG GIAO"`.
- **Bẫy 3 (Không có kết quả):** Trả về `0`.
- **Bẫy 5 (200.000 đơn):** Duyệt hết danh sách trong một lượt, không sửa `orders`.

### `orders_of(orders, buyer)`
- **Input:** `orders` (`list[dict]`), `buyer` (`str` — so sánh không phân biệt chữ thường).
- **Output thường:** `list[str]` chứa các mã đơn (`code`) của khách theo đúng thứ tự xuất hiện trong `orders`.
- **Bẫy 1 (Gõ vội):** `"An.Nguyen"` khớp với `"an.nguyen"`.
- **Bẫy 3 (Không có kết quả):** Trả về `[]`.
- **Bẫy 5 (200.000 đơn):** Duyệt một lượt giữ nguyên thứ tự gốc.

### `duplicate_codes(orders)`
- **Input:** `orders` (`list[dict]`).
- **Output thường:** `list[str]` gồm các mã đơn xuất hiện từ `2` lần trở lên, **mỗi mã xuất hiện đúng 1 lần**, sắp xếp tăng dần theo thứ tự từ điển.
- **Bẫy 3 (Không có mã trùng):** Trả về `[]`.
- **Bẫy 4 (Mã xuất hiện nhiều lần, ví dụ 3 lần):** Chỉ ghi mã đó **một lần duy nhất** trong kết quả.
- **Bẫy 5 (200.000 đơn):** Phải chạy xong trong `< 3` giây (nếu không dùng `set`/`dict`/`collections`, dùng sắp xếp bản sao mã đơn mất khoảng ~0,05–0,2 giây cho 200.000 phần tử) và không sửa `orders`.

### `handle(orders, line)`
- **Input:** `orders` (`list[dict]`), `line` (`str`).
- **Output thường:** Một chuỗi thông báo theo đúng định dạng bảng yêu cầu.
- **Bẫy 1 (Gõ vội / dư khoảng trắng):** Bỏ khoảng trắng đầu/cuối, tách từ bằng `.split()` (tự gộp nhiều khoảng trắng liên tiếp), tên lệnh không phân biệt hoa/thường (`tim`, `TIM`, `dem`, `khach`, `TRUNG`).
- **Bẫy 2 (Thiếu thông tin / dòng trống / lệnh lạ):**
  - Dòng rỗng hoặc chỉ toàn khoảng trắng $\rightarrow$ `"Chưa nhập lệnh."`
  - Tên lệnh không nằm trong `{"TIM", "DEM", "KHACH", "TRUNG"}` $\rightarrow$ `f"Lệnh không hợp lệ: {cmd}"`
  - `TIM` thiếu `<mã đơn>` $\rightarrow$ `"Thiếu thông tin. Cú pháp: TIM <mã đơn>"`
  - `DEM` thiếu `<trạng thái>` $\rightarrow$ `"Thiếu thông tin. Cú pháp: DEM <trạng thái>"`
  - `KHACH` thiếu `<mã khách>` $\rightarrow$ `"Thiếu thông tin. Cú pháp: KHACH <mã khách>"`
- **Bẫy 3 (Không có kết quả):**
  - Không tìm thấy mã đơn: `f"Không tìm thấy {target_code} (đã xét {checked} đơn)."`
  - Khách chưa có đơn: `f"Khách {target_buyer} chưa có đơn."`
  - Không có mã trùng: `"Không có mã đơn trùng."`

---

## 2. Cách làm và trường hợp tốt nhất / xấu nhất

- **`find_order(orders, code)`:** Duyệt tuần tự từng đơn từ đầu danh sách, tăng biến đếm `checked` cho mỗi đơn xét qua; so sánh `order["code"].upper() == target`. Gặp mã khớp thì trả về `(idx + 1, checked)` ngay.
  - *Tốt nhất:* Đơn cần tìm nằm ở ngay phần tử đầu tiên (`checked = 1`, $O(1)$).
  - *Xấu nhất:* Đơn nằm ở cuối danh sách hoặc không tồn tại (`checked = n`, $O(n)$).
- **`count_status(orders, status)`:** Duyệt toàn bộ `orders`, chuẩn hóa chữ thường (`casefold()` hoặc `lower()`) rồi cộng biến đếm khi khớp trạng thái.
  - *Không có trường hợp tốt/xấu khác biệt về số lần duyệt:* Luôn phải xét hết $n$ đơn để không bỏ sót đơn ở cuối.
- **`orders_of(orders, buyer)`:** Duyệt toàn bộ `orders`, so sánh `order["buyer"].lower() == target_buyer` và nối `order["code"]` vào danh sách kết quả theo thứ tự duyệt.
  - *Không có trường hợp tốt/xấu khác biệt về số lần duyệt:* Luôn duyệt hết $n$ đơn để lấy đủ các đơn theo đúng thứ tự.
- **`duplicate_codes(orders)`:** Trích danh sách các mã đơn sang một list mới (`codes = [o["code"] for o in orders]`), gọi `codes.sort()` để sắp xếp tăng dần, sau đó duyệt qua list đã sắp xếp để gom các mã có ít nhất 2 phần tử kề nhau bằng nhau (chỉ ghi vào kết quả khi `code != last_added`).
  - *Tốt nhất:* Không có mã nào trùng nhau (vẫn phải trích xuất và sắp xếp toàn bộ $n$ mã, $O(n \log n)$).
  - *Xấu nhất:* Nhiều mã trùng nhau hoặc toàn bộ mã đều trùng nhau (vẫn là $O(n \log n)$ nhờ Timsort của Python).

---

## 3. So sánh hai cách làm `duplicate_codes` với 200.000 đơn & mã giả

1. **Cách 1 — So sánh từng cặp (`for i` lồng `for j`):** Với $n = 200.000$, số phép so sánh lên tới khoảng $\frac{200.000 \times 199.999}{2} \approx 2 \times 10^{10}$ phép so sánh $\rightarrow$ tốn hàng chục phút đến hàng giờ, **rớt yêu cầu chạy dưới 3 giây**.
2. **Cách 2 — Sắp xếp bản sao danh sách mã đơn (`codes.sort()`):** Tạo list mới chứa các mã đơn (không đụng tới `orders`), sắp xếp bằng `list.sort()` ($O(n \log n)$), rồi quét một lượt qua các phần tử liền kề. Với $200.000$ đơn, chạy nhanh trong tích tắc (dưới `1` giây), thỏa mãn ràng buộc không dùng `set`/`dict`/`collections` và không sửa `orders`.

**Mã giả (`duplicate_codes` bằng sắp xếp bản sao):**
```text
HÀM duplicate_codes(orders):
    NẾU orders rỗng:
        TRẢ VỀ []
    TẠO danh sách codes = [order["code"] VỚI MỖI order TRONG orders]
    SẮP XẾP TĂNG DẦN codes (sắp xếp tại chỗ trên bản sao codes)
    TẠO danh sách duplicates = []
    ĐẶT last_dup = None
    ĐẶT i = 0
    LẶP KHI i + 1 < độ dài(codes):
        NẾU codes[i] == codes[i + 1]:
            NẾU codes[i] != last_dup:          # <-- Chỗ bảo đảm mỗi mã chỉ ghi 1 lần
                THÊM codes[i] VÀO duplicates
                last_dup = codes[i]
        TĂNG i LÊN 1
    TRẢ VỀ duplicates