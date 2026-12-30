# Đối chiếu hai lớp quản lý tồn kho bằng chuỗi thao tác ngẫu nhiên trên KiotViet

### 1. Bối cảnh & Vấn đề

![Bán hết sạch một mặt hàng thì bản mới từ chối xuất; lỗi chỉ lộ ra sau một chuỗi thao tác nhập, xuất.](minh_hoa.png)

*Bán hết sạch một mặt hàng thì bản mới từ chối xuất; lỗi chỉ lộ ra sau một chuỗi thao tác nhập, xuất.*

Bạn là kỹ sư phần mềm trong nhóm kho hàng của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Lớp quản lý tồn kho `StockBrute` lưu bằng list nên chậm dần khi cửa hàng có nhiều mã. Một đồng nghiệp viết `StockV1` dùng từ điển; các test viết tay đều xanh, nhưng cửa hàng báo: bán hết sạch một mặt hàng thì phần mềm từ chối xuất. Lỗi kiểu này không nằm ở một lời gọi mà ở **một chuỗi thao tác**: kết quả của thao tác sau phụ thuộc trạng thái do các thao tác trước để lại. Bạn mở rộng kiểm thử đối chiếu (Lesson 02) cho đối tượng có trạng thái: sinh chuỗi thao tác ngẫu nhiên, chạy trên hai kho, tìm thao tác đầu tiên khác nhau, rồi thu nhỏ chuỗi.

### 2. Yêu cầu nghiệp vụ

**2.1. Lớp `StockFast`** (dùng từ điển), cùng bốn phương thức với `StockBrute`: `add(code, quantity)` trả `None`; `remove(code, quantity)` đủ hàng thì trừ và trả `True`, không đủ thì **giữ nguyên** và trả `False`; `quantity(code)`; `codes()` trả list mã **còn hàng**, xếp tăng dần.

**2.2. `random_ops(rng, count)`**: list `count` thao tác, mỗi thao tác là một tuple: `("add", mã, số lượng)`, `("remove", mã, số lượng)`, `("quantity", mã)` hoặc `("codes",)`. Sinh theo đúng thứ tự: loại thao tác bằng `rng.choice(["add", "remove", "quantity", "codes"])`; rồi mã `"SP" + str(rng.randint(1, 3))` (trừ `codes`); rồi số lượng `rng.randint(1, 4)` (chỉ `add`, `remove`).

**2.3. `run_ops(stock, ops)`**: thực hiện lần lượt, trả list kết quả của từng thao tác.

**2.4. `first_diff(make_fast, make_brute, ops)`**: tạo **hai kho mới** bằng `make_fast()` và `make_brute()`, chạy cùng chuỗi; trả số thứ tự (từ 1) của thao tác đầu tiên có kết quả khác nhau, hoặc `None`.

**2.5. `shrink_ops(ops, make_fast, make_brute)`**: thu nhỏ chuỗi như `shrink` của Lesson 02: bỏ thử từng thao tác từ trái sang, chuỗi ngắn hơn vẫn làm hai kho khác nhau thì giữ và xét lại từ đầu.

**2.6. `audit(name, make_fast, make_brute, seed, rounds, count)`**: đối chiếu `rounds` chuỗi sinh nối tiếp từ `random.Random(seed)`; trả dòng kết quả đúng mẫu ở kịch bản.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Xuất đúng bằng số tồn.** Tồn 3, xuất 3: được phép, tồn về 0 và mã **biến mất** khỏi `codes()`; nhập lại thì mã xuất hiện lại.

**Bẫy 2 — Mã chưa từng nhập.** `quantity` trả 0, `remove` trả `False`, không báo lỗi, không tạo mã mới trong `codes()`.

**Bẫy 3 — Mỗi lần đối chiếu là hai kho mới.** Dùng lại kho của lần trước thì trạng thái cũ làm sai kết quả, và việc thu nhỏ mất ý nghĩa.

**Bẫy 4 — Thao tác đứng sau thao tác khác nhau đầu tiên.** Thu nhỏ có thể bỏ được cả các thao tác đứng sau chỗ khác nhau; kết quả cuối phải là chuỗi mà bỏ thêm thao tác nào hai kho cũng khớp. Không sửa chuỗi của người gọi.

**Bẫy 5 — Chuỗi rỗng, chuỗi dài.** Chuỗi rỗng: `None`. `StockFast` phải khớp `StockBrute` trên các chuỗi 400 thao tác.

**Kịch bản chạy thử.** Chạy `python doi_chieu_kho.py` phải in ra đúng:

```plaintext
[None, False, True, 0, []]
[None, False, False, 3, ['SP1']]
3
[('quantity', 'SP1'), ('add', 'SP3', 3), ('codes',), ('codes',)]
StockV1: khác nhau ở chuỗi số 16, thu nhỏ còn [('add', 'SP3', 4), ('remove', 'SP3', 4)]
StockFast: khớp cả 100 chuỗi
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm, phương thức trong trường hợp thường và trong từng bẫy.
- Đọc `StockV1`: chỉ ra **hai** chỗ khác với `StockBrute`. Chỗ nào làm lộ được bằng một chuỗi thao tác (ghi chuỗi ngắn nhất)? Chỗ nào đang bị lỗi kia **che** nên chưa chuỗi nào làm lộ, và sau khi sửa lỗi thứ nhất thì chuỗi nào làm lộ nó?
- Giải thuật `first_diff` và `shrink_ops` từng bước, kèm lưu đồ; chạy tay `shrink_ops` trên chuỗi năm thao tác của kịch bản.
- Bảng Big-O của bốn phương thức ở `StockBrute` và `StockFast` theo số mã m.

**(2) Triển khai code**

- Viết lớp `StockFast` và các hàm còn trống trong `doi_chieu_kho.py`. Không đổi tên, tham số, chuỗi thông báo; không sửa `StockBrute`, `StockV1`.
- Xử lý đủ 5 bẫy; `python doi_chieu_kho.py` in đúng kịch bản; `pytest -q` xanh cả 12 test có sẵn.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: với 500 chuỗi (hạt giống cố định), đếm số chuỗi bắt được lỗi của `StockV1` khi đổi **số mã** (3, 50, 1.000), **khoảng số lượng** (1 đến 4, 1 đến 1.000) và **độ dài chuỗi** (6, 12, 24). Ghi phiên bản Python.
- Lập bảng kết quả và giải thích: vì sao ít mã và số lượng nhỏ lại bắt lỗi tốt hơn; liên hệ với quy tắc "dữ liệu ngắn và hẹp" của Lesson 02.
- Chuỗi dài hơn bắt lỗi nhiều hơn nhưng khó đọc hơn: việc thu nhỏ giải quyết điều đó thế nào? Đề xuất bộ tham số bạn sẽ dùng cho nhóm. Ghi nguồn đã đọc (từ khóa gợi ý: kiểm thử dựa trên mô hình).

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex18`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-18 rồi chép các tệp vào kho: `doi_chieu_kho.py`, `test_doi_chieu_kho.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `doi_chieu_kho.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số liệu phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
