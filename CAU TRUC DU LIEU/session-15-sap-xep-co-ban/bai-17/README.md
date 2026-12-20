# Bộ lọc sắp xếp nhiều tiêu chí trên trang tìm kiếm Lazada

### 1. Bối cảnh & Vấn đề

![Khách chọn "giá tăng" rồi "đánh giá giảm"; trang kết quả phải xếp đúng theo cả hai tiêu chí cùng lúc.](minh_hoa.png)

*Khách chọn "giá tăng" rồi "đánh giá giảm"; trang kết quả phải xếp đúng theo cả hai tiêu chí cùng lúc.*

Bạn là kỹ sư phần mềm phụ trách tính năng **bộ lọc sắp xếp** trên trang tìm kiếm của Lazada.

Khách có thể chọn **nhiều tiêu chí** cùng lúc theo thứ tự ưu tiên, ví dụ "giá tăng" rồi "đánh giá giảm": món rẻ hơn đứng trước; hai món cùng giá thì món đánh giá cao hơn đứng trước. Mỗi sản phẩm là một `dict` gồm `code`, `price` (nghìn đồng), `rating` (sao), `sold` (số đã bán). Dữ liệu đến từ nhiều dịch vụ nên có sản phẩm **thiếu trường**. Tên tiêu chí đến từ thanh địa chỉ nên có thể viết hoa, thừa khoảng trắng hoặc bị lặp.

Bộ lọc được dùng ở mọi trang tìm kiếm, nên một lỗi nhỏ trong thứ tự (hai món cùng giá đảo chỗ mỗi lần tải lại trang) cũng làm khách mất niềm tin và làm nhóm phân tích không so được số liệu giữa hai lần tìm.

Bốn tiêu chí hợp lệ: `giá tăng`, `giá giảm`, `đánh giá giảm`, `bán chạy` (số đã bán giảm dần). Hai sản phẩm bằng nhau ở mọi tiêu chí đã chọn thì **mã nhỏ hơn** đứng trước; không chọn tiêu chí nào thì xếp theo mã.

Bạn phụ trách trọn tính năng: tự chọn thuật toán đã học và tự thiết kế cách so sánh hai sản phẩm theo một list tiêu chí bất kỳ. Không dùng `sort()`, `sorted()` trong `bo_loc.py`.

### 2. Yêu cầu nghiệp vụ

**2.1. `check_criteria(criteria)`**: chuẩn hóa từng tiêu chí (bỏ khoảng trắng hai đầu, chữ thường), bỏ tiêu chí lặp (giữ lần đầu), trả về `(list tiêu chí, None)`; gặp tiêu chí sai thì trả về `([], "Tiêu chí không hợp lệ: <tiêu chí như khách gõ>")`.

**2.2. `sort_products(products, criteria)`**: trả về list mã sản phẩm theo thứ tự lọc, tiếp theo là các dòng `Bỏ qua <mã>: thiếu trường <tên trường>` (trường thiếu đầu tiên theo thứ tự `code`, `price`, `rating`, `sold`), theo thứ tự nhận. Tiêu chí sai thì trả về list chỉ một dòng lỗi. Không sửa `products`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Tiêu chí lặp, viết khác kiểu.** `["Bán chạy ", "giá tăng", "bán chạy"]` tương đương `["bán chạy", "giá tăng"]`.

**Bẫy 2 — Tiêu chí sai.** `["giá tăng", "mới nhất"]` trả về `["Tiêu chí không hợp lệ: mới nhất"]`, không xếp gì.

**Bẫy 3 — Bằng nhau ở mọi tiêu chí.** `SP301` và `SP306` cùng giá, cùng sao, cùng số bán: `SP301` đứng trước. Không tiêu chí nào: xếp theo mã.

**Bẫy 4 — Thiếu trường.** `SP305` không có `sold`: bỏ qua với dòng thông báo, kể cả khi tiêu chí đã chọn không dùng tới `sold`.

**Bẫy 5 — 2.000 sản phẩm, ba tiêu chí.** Xong trong 4 giây, đúng thứ tự.

**Kịch bản chạy thử.** Chạy `python bo_loc.py` phải in ra đúng:

```plaintext
['SP302', 'SP304', 'SP303', 'SP301', 'SP306', 'Bỏ qua SP305: thiếu trường sold']
['SP304', 'SP301', 'SP306', 'SP302', 'SP303', 'Bỏ qua SP305: thiếu trường sold']
['SP301', 'SP302', 'SP303', 'SP304', 'SP306', 'Bỏ qua SP305: thiếu trường sold']
['Tiêu chí không hợp lệ: mới nhất']
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của hai hàm, trong trường hợp thường và trong từng bẫy.
- Thiết kế hàm "sản phẩm a đứng trước sản phẩm b" theo một list tiêu chí bất kỳ: giải thuật từng bước và lưu đồ. Vì sao không thể xếp lần lượt theo từng tiêu chí bằng thuật toán đã học rồi mong kết quả đúng?
- Chọn thuật toán sắp xếp và nêu lý do; chạy tay kịch bản đầu tiên (`giá tăng`, `đánh giá giảm`): ghi list sau mỗi lượt.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp theo n sản phẩm và c tiêu chí: Big-O thời gian (tốt nhất, xấu nhất) và bộ nhớ phụ.

**(2) Triển khai code**

- Viết thân các hàm trong `bo_loc.py`. Không đổi tên, tham số, thông báo; được thêm hàm phụ.
- Không dùng `sort()`, `sorted()` trong `bo_loc.py`.
- Xử lý đủ 5 bẫy; `python bo_loc.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ quyết định thứ tự.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu tham số `key` và `reverse` của `sorted()` (Session 17 học kỹ): làm sao một `key` dạng tuple như `(giá, -sao, -đã bán, mã)` thay được hàm so sánh của bạn? Vì sao dùng số âm cho tiêu chí giảm dần, và khi nào cách đó không dùng được (gợi ý: tiêu chí là chuỗi)?
- Tạo `nghien_cuu.py`: viết lại bộ lọc bằng `sorted(key=...)`, kiểm tra cho cùng kết quả với hàm của bạn trên 2.000 sản phẩm, đo thời gian hai cách bằng `timeit`.
- Kết luận gửi nhóm: khi nào dùng `sorted` có sẵn, khi nào cần hàm tự viết. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex17`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-17 rồi chép các tệp vào kho: `bo_loc.py`, `test_bo_loc.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bo_loc.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
