# Đối soát giỏ hàng giữa ứng dụng và web của Lazada

### 1. Bối cảnh & Vấn đề

![Cùng một khách, hai giỏ hàng trên ứng dụng và trên web phải khớp từng món trước giờ thanh toán.](minh_hoa.png)

*Cùng một khách, hai giỏ hàng trên ứng dụng và trên web phải khớp từng món trước giờ thanh toán.*

Bạn là kỹ sư phần mềm trong nhóm giỏ hàng của Lazada.

Khách có thể thêm hàng vào giỏ trên **ứng dụng** điện thoại và trên **trang web**. Hai nơi lưu giỏ riêng rồi đồng bộ với nhau; mỗi giỏ là list mã món (ví dụ `SKU101`), một món mua hai cái thì mã xuất hiện hai lần. Thứ tự trong list là thứ tự khách bấm "Thêm vào giỏ", nên **thứ tự không quan trọng** khi đối soát: hai giỏ khớp khi có đúng các món như nhau với **đúng số lần** như nhau.

Trước giờ thanh toán của các đợt sale lớn, hệ thống đối soát hàng triệu cặp giỏ. Giỏ của khách sỉ có tới vài nghìn món, và vì hệ thống kho đã gom món theo mã nên phần lớn các giỏ **gần như đã xếp theo mã**. Đối soát sai làm khách thanh toán thiếu món đã chọn trên điện thoại, hoặc bị tính tiền một món đã xóa trên web; đối soát chậm làm hàng chờ thanh toán ùn lại đúng lúc mở sale.

Nhóm cần **hai giải pháp khác nhau** cho việc đối soát, so sánh, rồi chọn một. Chỉ dùng kiến thức đã học trong môn đến buổi này; không dùng `sort()`, `sorted()`, `set`, `dict`, `count()`, `collections`.

### 2. Yêu cầu nghiệp vụ

**2.1. `same_items_v1(cart_a, cart_b)` và `same_items_v2(cart_a, cart_b)`**: `True` nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; ngược lại `False`. Hai hàm cho cùng kết quả trên mọi đầu vào nhưng khác nhau về cách làm; cả hai **không sửa** hai giỏ.

**2.2. `compare_carts(cart_a, cart_b)`**: dòng kết quả, dùng giải pháp bạn chọn; kiểm tra số món trước:

```plaintext
Lệch số món: ứng dụng 5, web 4
Khớp 5 món
Lệch món: cần đồng bộ lại
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Khác thứ tự.** `["SKU203", "SKU101"]` và `["SKU101", "SKU203"]` là khớp.

**Bẫy 2 — Cùng các mã nhưng khác số lần.** `["A", "A", "B"]` và `["A", "B", "B"]` cùng độ dài, cùng các mã khác nhau, nhưng **lệch**. Cách chỉ kiểm tra "mỗi món của giỏ này có trong giỏ kia" sẽ sai bẫy này.

**Bẫy 3 — Giỏ rỗng và khác độ dài.** Hai giỏ rỗng là `Khớp 0 món`; khác độ dài in đúng hai số món.

**Bẫy 4 — Không sửa giỏ.** Sau khi gọi, cả hai giỏ giữ nguyên thứ tự khách đã thêm.

**Bẫy 5 — Giỏ sỉ gần xếp theo mã.** Hai giỏ 3.000 món, gần như đã xếp theo mã (chỉ một cặp kề nhau bị đổi chỗ): `compare_carts` gọi 20 lần phải xong trong **1 giây**. Hãy đo để biết giải pháp nào đạt.

**Kịch bản chạy thử.** Chạy `python doi_soat_gio.py` phải in ra đúng (dòng đầu in thêm kết quả của hai giải pháp để đối chiếu):

```plaintext
Khớp 5 món True True
Lệch món: cần đồng bộ lại
Lệch số món: ứng dụng 5, web 4
Khớp 0 món
Giỏ ứng dụng: ['SKU203', 'SKU101', 'SKU101', 'SKU450', 'SKU377']
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Đề xuất và phân tích nhiều giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của ba hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Đề xuất **ít nhất hai giải pháp** khác nhau. Với mỗi giải pháp: mô tả ý tưởng trong 2–3 câu, minh họa trên ví dụ của kịch bản, viết giải thuật từng bước (B1, B2, …) và vẽ lưu đồ.
- Đếm số phép so sánh của hai giải pháp với n = 500, 1.000, 2.000 món trên hai loại giỏ: gần xếp theo mã và xáo trộn (hạt giống cố định). Đo thêm thời gian bằng `timeit`; ghi phiên bản Python và máy đo.
- So sánh theo bảng 5 tiêu chí: thời gian (Big-O tốt nhất và xấu nhất), bộ nhớ phụ (Big-O), kết quả đo, độ dễ đọc và dễ bảo trì, mức phù hợp với bối cảnh (giỏ gần xếp theo mã, hàng triệu lần đối soát).
- Chọn giải pháp cho `compare_carts` và nêu lý do dựa trên bảng so sánh. Nếu giỏ luôn xáo trộn, lựa chọn có đổi không?

**(2) Chạy tay**

- Với mỗi giải pháp, chạy tay cặp giỏ ở dòng thứ hai của kịch bản: ghi dữ liệu trung gian (bản chép sau khi xếp, hoặc các món đã đánh dấu) và số phép so sánh tới khi có kết quả.

**(3) Triển khai code**

- Viết thân các hàm trong `doi_soat_gio.py`. Không đổi tên hàm, tham số, thông báo; được thêm hàm phụ.
- Hai hàm `_v1`, `_v2` cho cùng kết quả nhưng khác nhau về cách làm; `compare_carts` dùng giải pháp đã chọn.
- Không dùng `sort()`, `sorted()`, `set`, `dict`, `count()`, `collections`.
- Xử lý đủ 5 bẫy; `python doi_soat_gio.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 8 test có sẵn (các test về giải pháp chạy trên cả hai hàm).
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích nêu ý tưởng và độ phức tạp ở đầu mỗi hàm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex16`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-16 rồi chép các tệp vào kho: `doi_soat_gio.py`, `test_doi_soat_gio.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `doi_soat_gio.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
