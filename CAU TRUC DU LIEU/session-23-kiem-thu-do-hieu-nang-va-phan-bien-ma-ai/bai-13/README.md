# Đo độ mạnh của bảng test bằng các bản lỗi cố ý trên KiotViet

### 1. Bối cảnh & Vấn đề

![Bảng test bốn dòng vẫn xanh khi hàm tính giá sỉ bị sửa nhầm >= thành >; bạn viết công cụ chấm điểm bảng test.](minh_hoa.png)

*Bảng test bốn dòng vẫn xanh khi hàm tính giá sỉ bị sửa nhầm >= thành >; bạn viết công cụ chấm điểm bảng test.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Cửa hàng bán sỉ tính tiền bằng `bulk_price(quantity, price)`: mua **từ 10 món** giảm 5%, **từ 50 món** giảm 10%, tiền làm tròn xuống (nghìn đồng). Hàm đã đúng, nhưng bảng test của nó "xanh" nói lên điều gì? Bảng bốn dòng của một đồng nghiệp cũng xanh, và vẫn xanh khi ai đó sửa nhầm `>=` thành `>`. Để biết một bảng test **mạnh đến đâu**, nhóm dùng năm **bản lỗi cố ý** (`MUTANTS`, có sẵn): mỗi bản là hàm đúng bị sửa sai một chỗ, đúng kiểu các lỗi mà năm nhóm biên của Lesson 01 nhắm tới. Bảng test mạnh là bảng làm **mọi** bản lỗi không đạt. Bạn viết công cụ chấm điểm bảng test và rút gọn bảng.

Nhắc lại kiến thức (Lesson 01):

- Bảng test đi qua năm nhóm biên; với hàm có **mốc** (từ 10 món, từ 50 món), giá trị nằm đúng trên mốc và ngay dưới mốc là nơi lỗi nhầm `>=` với `>` lộ ra.
- Mỗi dòng của bảng là một test riêng; một dòng làm hàm báo lỗi cũng là một dòng không đạt.
- Bảng test "xanh" trên hàm đúng chỉ cho biết hàm qua được các dòng đã viết. Muốn biết bảng có đủ mạnh không, hãy chạy nó trên các bản sai và xem nó có chuyển sang đỏ không.

### 2. Yêu cầu nghiệp vụ

Mỗi dòng của bảng có dạng `((quantity, price), expected)`.

**2.1. `killed_by(case, mutants)`**: list số thứ tự (từ 1) các bản lỗi mà dòng bắt được, tức là bản lỗi trả khác `expected` **hoặc báo lỗi**.

**2.2. `survivors(cases, mutants)`**: list số thứ tự các bản lỗi không bị dòng nào bắt.

**2.3. `score_line(cases, mutants)`**: `điểm đột biến <bị bắt>/<tổng> (<phần trăm>%), lọt: bản 1, bản 2` hoặc `lọt: không`; phần trăm làm tròn xuống.

**2.4. `useless_rows(cases, mutants)`**: số thứ tự các dòng không bắt được bản lỗi nào.

**2.5. `minimize(cases, mutants)`**: chọn bảng rút gọn theo cách **tham lam**: B1 trong các dòng, tìm dòng bắt được nhiều bản lỗi **chưa bị bắt** nhất; B2 nếu không dòng nào bắt thêm được thì dừng; B3 thêm dòng đó vào bảng rút gọn, đánh dấu các bản lỗi nó bắt, quay lại B1. Hòa thì lấy dòng **đứng trước**. Trả list số thứ tự theo **thứ tự chọn**.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Bản lỗi báo lỗi.** Một bản lỗi dừng vì `ZeroDivisionError` là bị bắt, không làm công cụ dừng.

**Bẫy 2 — Dòng "vô dụng" với bộ bản lỗi này.** Ba dòng của bảng tám dòng không bắt được bản nào. Chúng chưa chắc thừa (bộ bản lỗi chỉ có năm bản), nhưng không làm bảng mạnh hơn trước các lỗi đã biết.

**Bẫy 3 — Lợi ích còn lại, không phải tổng.** Ở B1 chỉ đếm các bản lỗi **chưa bị bắt**. Một dòng bắt ba bản đã bị bắt hết thì lợi ích bằng 0.

**Bẫy 4 — Rỗng.** Bảng rỗng: mọi bản lỗi đều lọt. Không có bản lỗi nào: điểm `0/0 (100%)`, bảng rút gọn rỗng. Không được chia cho 0.

**Bẫy 5 — Điểm 100% chưa phải bảo đảm.** Bảng rút gọn ba dòng vẫn đạt 5/5 nhưng mất các dòng thuộc nhóm "một phần tử" và "dưới mốc". Hãy ghi nhận xét của bạn về điều này trong phần phân tích.

**Kịch bản chạy thử.** Chạy `python do_manh_bang_test.py` phải in ra đúng:

```plaintext
Bảng của đồng nghiệp: điểm đột biến 1/5 (20%), lọt: bản 1, bản 2, bản 3, bản 5
Bảng tám dòng       : điểm đột biến 5/5 (100%), lọt: không
  dòng 1 ((5, 20), 100) bắt []
  dòng 2 ((10, 20), 190) bắt [1, 3]
  dòng 3 ((9, 20), 180) bắt []
  dòng 4 ((50, 20), 900) bắt [2, 4]
  dòng 5 ((49, 20), 931) bắt [3]
  dòng 6 ((0, 20), 0) bắt [5]
  dòng 7 ((100, 10), 900) bắt [4]
  dòng 8 ((1, 7), 7) bắt []
Dòng không bắt được gì: [1, 3, 8]
Bảng rút gọn gồm các dòng: [2, 4, 6]
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của năm hàm trong trường hợp thường và trong từng bẫy.
- Với mỗi bản lỗi: tính tay một dòng dữ liệu bắt được nó và giải thích vì sao bảng của đồng nghiệp để lọt.
- Giải thuật `minimize` từng bước và lưu đồ; chạy tay trên bảng tám dòng, ghi lợi ích còn lại của từng dòng ở mỗi lượt chọn.
- Nhận xét: bảng rút gọn có nên thay bảng tám dòng không? Nêu một bản lỗi thứ sáu (tự nghĩ) mà bảng rút gọn để lọt nhưng bảng tám dòng bắt được, hoặc giải thích vì sao không có.
- Độ phức tạp của `minimize` theo số dòng r và số bản lỗi m.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `do_manh_bang_test.py`; được thêm hàm phụ. Không đổi tên, tham số, chuỗi thông báo; không sửa các phần ghi "Có sẵn", `MUTANTS`, `TABLE`, `WEAK`.
- Xử lý đủ 5 bẫy; `python do_manh_bang_test.py` in đúng kịch bản; `pytest -q` xanh cả 9 test có sẵn.
- Mã sạch, tên biến theo snake_case, có chú thích ở chỗ xử lý hòa và chỗ dừng của `minimize`.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex13`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-13 rồi chép các tệp vào kho: `do_manh_bang_test.py`, `test_do_manh_bang_test.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `do_manh_bang_test.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
