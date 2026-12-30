# Thu nhỏ bộ dữ liệu sai theo hai chiều trên KiotViet

### 1. Bối cảnh & Vấn đề

![Bỏ bớt phần tử còn [200, 90]; giảm tiếp giá trị còn [166, 90], tổng đúng 256, chỉ thẳng vào mốc 255 của bộ đếm.](minh_hoa.png)

*Bỏ bớt phần tử còn [200, 90]; giảm tiếp giá trị còn [166, 90], tổng đúng 256, chỉ thẳng vào mốc 255 của bộ đếm.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Phép đối chiếu (Lesson 02) thường bắt lỗi ở những bộ dữ liệu rườm rà, ví dụ số món bán năm ngày `[40, 100, 250, 100, 3]`. Bỏ bớt phần tử mới là một nửa việc thu nhỏ: bộ `[200, 90]` vẫn chưa cho thấy ngay lỗi nằm ở mốc 255, trong khi `[166, 90]` có tổng đúng 256. Nhóm cần công cụ thu nhỏ theo **hai chiều**: bỏ phần tử, rồi **giảm giá trị** của các phần tử còn lại, để bộ sai cuối cùng chỉ còn đúng thứ làm lộ lỗi. Ba hàm `average_wrong`, `over_limit_wrong`, `counter_overflow` (có sẵn) cho biết một bộ số món bán (các số nguyên không âm) có làm lộ một lỗi cụ thể hay không.

Nhắc lại kiến thức (Lesson 02):

- Sau khi đối chiếu tìm ra một bộ sai, việc đầu tiên là **thu nhỏ** nó: thử bỏ từng phần tử; hai hàm vẫn khác nhau thì giữ bản ngắn hơn và làm lại, đến khi bỏ phần tử nào cũng hết sai.
- Sau mỗi lần bỏ thành công phải xét lại từ vị trí đầu, vì vị trí của các phần tử phía sau đã đổi.
- Bộ đã thu nhỏ dễ chạy tay, cho thấy nguyên nhân, và được thêm vào bảng test biên như một dòng mới.
- Công cụ thu nhỏ chỉ đọc dữ liệu của người gọi: mọi bản thử là một list mới (`data[:k] + data[k + 1:]`).

### 2. Yêu cầu nghiệp vụ

**2.1. `shrink_list(data, fails)`**: bỏ thử từng phần tử từ trái sang; bản ngắn hơn vẫn lộ lỗi thì giữ và **xét lại từ vị trí đầu**; dừng khi bỏ phần tử nào cũng hết lỗi. Trả list mới.

**2.2. `shrink_values(data, fails)`**: đi từng vị trí từ trái sang. Tại một vị trí có giá trị `v`, thử lần lượt các ứng viên `0`, `1`, `v // 2`, `v - 1` (chỉ thử ứng viên **nhỏ hơn `v` và không âm**); nhận **ứng viên đầu tiên** còn làm lộ lỗi rồi **thử tiếp trên chính vị trí đó** với giá trị mới; không ứng viên nào được thì sang vị trí kế. Trả list mới, cùng độ dài.

**2.3. `minimal_case(data, fails)`**: bộ gốc không lộ lỗi thì trả `None`. Ngược lại lặp: `shrink_list` rồi `shrink_values`; dừng khi một lượt không làm bộ dữ liệu đổi nữa.

**2.4. `explain(data, fails)`**: `<bộ gốc> → <bộ nhỏ nhất> (k phần tử, tổng s)` hoặc `<bộ gốc>: bộ này không làm lộ lỗi`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Giá trị không giảm được.** Lỗi mốc 100 chỉ lộ khi có đúng số 100: mọi ứng viên đều làm hết lỗi, giá trị giữ nguyên.

**Bẫy 2 — Giảm xong lại bỏ được.** Sau khi giảm giá trị, có thể bỏ thêm được phần tử; vì vậy `minimal_case` phải lặp cả hai chiều tới khi ổn định.

**Bẫy 3 — Giá trị lớn.** Chỉ trừ 1 mỗi lần thì với giá trị 90.000 phải thử hàng chục nghìn lần. Thứ tự ứng viên `0`, `1`, nửa giá trị, rồi mới trừ 1 giúp `minimal_case([90000, 5, 80000], ...)` xong trong **2 giây**.

**Bẫy 4 — Không sửa dữ liệu của người gọi.** Cả ba hàm trả list mới; list được truyền vào còn nguyên. `shrink_list` trả list mới ngay cả khi không bỏ được phần tử nào.

**Bẫy 5 — Rỗng và bộ không lộ lỗi.** `shrink_values([])` trả `[]`; `minimal_case` trả `None`; `explain` ghi rõ bộ không làm lộ lỗi.

**Kịch bản chạy thử.** Chạy `python thu_nho_hai_chieu.py` phải in ra đúng:

```plaintext
[12, 7, 9] → [0, 1] (2 phần tử, tổng 1)
[40, 100, 250, 100, 3] → [100] (1 phần tử, tổng 100)
[200, 30, 100, 90] → [166, 90] (2 phần tử, tổng 256)
[10, 20, 30]: bộ này không làm lộ lỗi
[200, 90] [166, 90]
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của bốn hàm trong trường hợp thường và trong từng bẫy.
- Giải thuật `shrink_values` từng bước (B1, B2, …) và lưu đồ.
- Chạy tay `minimal_case([200, 30, 100, 90], counter_overflow)`: ghi từng lần bỏ phần tử, từng ứng viên được thử và được nhận ở mỗi vị trí.
- Với mỗi bộ nhỏ nhất của kịch bản, nêu điều nó cho biết về lỗi (ví dụ: tổng 256 chỉ ra mốc 255). Vì sao `[166, 90]` chưa phải bộ có tổng 256 "đẹp nhất", và giải thuật này có bảo đảm tìm ra bộ một phần tử `[256]` không?
- Ước lượng số lần gọi `fails` của `shrink_values` cho một vị trí có giá trị v, khi dùng và khi không dùng ứng viên nửa giá trị.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `thu_nho_hai_chieu.py`. Không đổi tên, tham số, chuỗi thông báo; không sửa ba hàm ghi "Có sẵn".
- Xử lý đủ 5 bẫy; `python thu_nho_hai_chieu.py` in đúng kịch bản; `pytest -q` xanh cả 8 test có sẵn.
- Mã sạch, tên biến theo snake_case, có chú thích ở chỗ chọn ứng viên và chỗ tạo bản sao.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex14`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-14 rồi chép các tệp vào kho: `thu_nho_hai_chieu.py`, `test_thu_nho_hai_chieu.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `thu_nho_hai_chieu.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
