# Lỗi dải "Giá tốt" trên trang shop Lazada

### 1. Bối cảnh nghiệp vụ

![Dải Giá tốt hiện đúng món rẻ nhất nhưng làm xáo trộn trang shop, và làm sập trang của shop nhỏ.](minh_hoa.png)

*Dải Giá tốt hiện đúng món rẻ nhất nhưng làm xáo trộn trang shop, và làm sập trang của shop nhỏ.*

Bạn là kỹ sư phần mềm trong nhóm trang shop của Lazada.

Trên trang của mỗi shop có dải **"Giá tốt"**: hiện k món rẻ nhất của shop, từ rẻ đến đắt. Một shop lớn có hàng nghìn món, nhưng dải chỉ hiện vài món (k thường là 3 đến 6). Vì vậy nhóm không xếp cả list mà chỉ chạy **k lượt** Selection sort (Lesson 01): sau lượt thứ `i`, phần tử ở vị trí `i` là giá nhỏ thứ `i + 1`, nên sau k lượt, k vị trí đầu là k giá thấp nhất theo thứ tự tăng dần.

Hàm `cheapest_k(prices, k)` theo đặc tả:

- Trả về **list mới** gồm k giá thấp nhất, tăng dần.
- **Không sửa** `prices`: list này vẫn được trang shop dùng để hiện các món theo thứ tự đăng bán.
- `k` do bộ phận marketing cấu hình cho từng shop: `k <= 0` nghĩa là **tắt** dải Giá tốt, trả về `[]`; `k` lớn hơn số món của shop thì trả về **mọi** giá, tăng dần.

Kịch bản kiểm tra (đoạn cuối tệp): một shop 9 món; lấy 3 món rẻ nhất; in lại list gốc; tắt dải với `k = 0`; một cấu hình nhập nhầm `k = -2`; một shop chỉ có 4 món nhưng cấu hình xin 10 món.

Kết quả đúng cần hiển thị:

```plaintext
Dải Giá tốt (3 món): [75, 99, 99]
Trang gốc vẫn theo thứ tự đăng bán: [259, 99, 149, 389, 129, 99, 459, 75, 199]
Tắt dải Giá tốt (k = 0): []
k = -2 do lỗi cấu hình: []
Shop chỉ có 4 món, xin 10: [60, 80, 95, 120]
```

### 2. Vấn đề hiện tại

Chủ shop và bộ phận marketing phản ánh:

- Sau khi dải "Giá tốt" hiện ra, các món trên trang shop không còn theo thứ tự đăng bán nữa.
- Shop đã tắt dải Giá tốt bằng một cấu hình lỗi (`k = -2`) mà dải vẫn hiện, lại hiện gần hết các món.
- Shop nhỏ có ít món hơn cấu hình thì trang báo lỗi và không mở được.

Nhắc lại kiến thức (Lesson 01, 04):

- Selection sort sau `i` lượt đã đặt đúng `i` phần tử nhỏ nhất ở đầu list; chạy k lượt tốn (n − 1) + (n − 2) + … + (n − k) phép so sánh, ít hơn nhiều so với xếp cả list khi k nhỏ.
- Xếp tại chỗ sửa chính list được truyền vào; muốn giữ list gốc phải chép trước.
- `prices[:k]` với k âm **không** trả về list rỗng: lát cắt `[:-2]` bỏ hai phần tử cuối.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `gia_tot.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def cheapest_k(prices, k):
    # Trả về k giá thấp nhất, tăng dần, cho dải "Giá tốt".
    # Chỉ chạy k lượt Selection sort (không cần xếp hết list): sau k lượt, k giá thấp nhất ở đầu.
    for i in range(k):
        min_index = i
        for j in range(i + 1, len(prices)):
            if prices[j] < prices[min_index]:
                min_index = j
        prices[i], prices[min_index] = prices[min_index], prices[i]
    return prices[:k]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
```

Kết quả hiển thị trên Console:

```plaintext
Dải Giá tốt (3 món): [75, 99, 99]
Trang gốc vẫn theo thứ tự đăng bán: [75, 99, 99, 389, 129, 149, 459, 259, 199]
Tắt dải Giá tốt (k = 0): []
k = -2 do lỗi cấu hình: [75, 99, 99, 389, 129, 149, 459]
Traceback (most recent call last):
  ...
    prices[i], prices[min_index] = prices[min_index], prices[i]
IndexError: list index out of range
```

Đối chiếu với kết quả đúng: list gốc của trang đã bị đổi; `k = 0` cho `[]` đúng nhưng `k = -2` lại trả về 7 giá; shop chỉ có 4 món làm chương trình dừng với `IndexError`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại với `k = 3` trên list 9 giá: ghi list sau mỗi lượt. Vì sao kết quả `[75, 99, 99]` đúng mà trang shop vẫn bị lỗi?
- Dòng nào làm list gốc bị đổi? Sửa thế nào để không đổi mà vẫn dùng đúng giải thuật?
- Với `k = -2`, vòng `for` chạy mấy lượt? `prices[:-2]` trả về gì? Vì sao `k = 0` lại tình cờ đúng?
- Với list 4 món và `k = 10`, lỗi xảy ra ở lượt nào, dòng nào? Vì sao?
- Sau khi sửa, chạy k lượt trên n món tốn bao nhiêu phép so sánh? Tính cho n = 2.000, k = 5 và so với xếp cả list.
- Khi nào nên chạy k lượt thay vì xếp cả list rồi cắt k phần tử đầu? Có khi nào hai cách tốn như nhau không?
- Bộ nhớ phụ của hàm sau khi sửa là bao nhiêu theo n? Có cách nào giữ list gốc mà không chép cả list không (chỉ cần nêu ý, không cần cài)?
- Ghi năm bộ dữ liệu thử: list rỗng; `k = 0`; `k` âm; `k` lớn hơn số món; giá trùng nhau. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `cheapest_k` trong `gia_tot.py` đúng đặc tả, vẫn chỉ chạy tối đa k lượt Selection sort. Không đổi tên hàm, tham số; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python gia_tot.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex06`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-06 rồi chép các tệp vào kho: `gia_tot.py`, `test_gia_tot.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `gia_tot.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
