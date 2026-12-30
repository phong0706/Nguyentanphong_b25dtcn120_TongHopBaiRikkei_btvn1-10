# Kiểm thử theo tính chất cho hàm xếp đơn hàng trên KiotViet

### 1. Bối cảnh & Vấn đề

![Không có bản đối chứng, vẫn kiểm tra được một hàm sắp xếp bằng bốn tính chất mà mọi kết quả đúng phải có.](minh_hoa.png)

*Không có bản đối chứng, vẫn kiểm tra được một hàm sắp xếp bằng bốn tính chất mà mọi kết quả đúng phải có.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Màn hình "Đơn trong ngày" xếp các đơn theo **giá trị tăng dần**; hai đơn cùng giá trị phải giữ **thứ tự đặt hàng** (sắp xếp ổn định, Session 15). Nhóm có bản đúng `sort_ok` và bốn bản viết lại còn lỗi `sort_v1` đến `sort_v4` (có sẵn). Kiểm thử đối chiếu cần một bản đối chứng chắc chắn đúng; khi **không có** bản đối chứng (hoặc chính bản đối chứng đang bị nghi ngờ), ta vẫn kiểm tra được kết quả bằng các **tính chất** mà mọi kết quả đúng đều phải có. Bạn viết bộ kiểm tra bốn tính chất của một hàm sắp xếp và chạy nó trên dữ liệu ngẫu nhiên nhỏ (Lesson 02).

Mỗi đơn là một bộ `(giá trị, mã đơn)`; hàm sắp xếp nhận list đơn và phải trả **list mới**.

### 2. Yêu cầu nghiệp vụ

**2.1. `is_sorted(orders)`**: giá trị không giảm từ trái sang phải.

**2.2. `same_items(before, after)`**: hai list có cùng các đơn với cùng số lần xuất hiện. **Không dùng hàm sắp xếp** (đang kiểm thử sắp xếp); dùng từ điển đếm.

**2.3. `is_stable(before, after)`**: với mỗi giá trị, các mã đơn có giá trị đó xuất hiện trong `after` theo đúng thứ tự như trong `before`.

**2.4. `check_sort(sort_func, orders)`**: gọi `sort_func` trên một **bản sao** của `orders`; trả list tên các tính chất bị vi phạm theo thứ tự của `PROPERTIES`: `đã xếp`, `đủ phần tử`, `ổn định`, `không sửa đầu vào` (vi phạm khi bản sao bị đổi, hoặc hàm trả lại chính list được truyền vào). Hàm báo lỗi thì trả `["báo lỗi <tên loại lỗi>"]`.

**2.5. `random_orders(rng)`**: số đơn từ 0 đến 6; đơn thứ k (đếm từ 1) là `(rng.randint(1, 3), "D" + str(k))`.

**2.6. `audit(name, sort_func, seed, count)`**: chạy `check_sort` trên `count` bộ sinh từ `random.Random(seed)`; trả dòng tổng kết đúng mẫu ở kịch bản, các tính chất theo thứ tự của `PROPERTIES`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đủ phần tử không chỉ là đủ số lượng.** `[(1, "D1"), (1, "D1"), (2, "D2")]` và `[(1, "D1"), (2, "D2"), (2, "D2")]` cùng dài 3 nhưng khác nhau. Mất một đơn hay thêm một đơn lạ đều là vi phạm.

**Bẫy 2 — Các tính chất độc lập nhau.** Kết quả có thể ổn định mà chưa xếp, hoặc đã xếp mà không ổn định. Mỗi tính chất được kiểm tra riêng, không dừng ở vi phạm đầu tiên.

**Bẫy 3 — Trả lại chính list đầu vào.** Hàm xếp tại chỗ rồi trả về chính list đó vi phạm `không sửa đầu vào`, kể cả khi list chỉ có một đơn và nội dung không đổi.

**Bẫy 4 — Hàm báo lỗi.** Bộ kiểm tra ghi nhận loại lỗi và chạy tiếp các bộ sau.

**Bẫy 5 — Rỗng và một đơn.** Mọi tính chất đều đúng với list rỗng. Dữ liệu của người gọi (`orders`) không được đổi sau `check_sort`.

**Kịch bản chạy thử.** Chạy `python tinh_chat_sap_xep.py` phải in ra đúng:

```plaintext
[(90, 'D4'), (120, 'D2'), (120, 'D5'), (250, 'D1'), (250, 'D3')]
sort_ok []
sort_v1 ['đủ phần tử', 'ổn định']
sort_v2 ['ổn định']
sort_v3 ['đã xếp']
sort_v4 ['không sửa đầu vào']
sort_ok: đạt cả 4 tính chất trên 200 bộ
sort_v2: ổn định sai 105/200 bộ
sort_v4: không sửa đầu vào sai 200/200 bộ
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của từng hàm trong trường hợp thường và trong từng bẫy.
- Đọc bốn bản lỗi: mỗi bản sai ở dòng nào, vi phạm tính chất nào, và bộ dữ liệu nhỏ nhất làm lộ.
- Giải thuật `same_items` và `is_stable` từng bước, kèm lưu đồ; chạy tay `is_stable` trên kịch bản với kết quả của `sort_v2`.
- Vì sao chỉ kiểm tra `đã xếp` là chưa đủ? Nêu một hàm sai mà vẫn qua tính chất này.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `tinh_chat_sap_xep.py`. Không đổi tên, tham số, chuỗi thông báo; không sửa các hàm ghi "Có sẵn"; không gọi `sorted` hay `.sort` trong `is_sorted`, `same_items`, `is_stable`.
- Xử lý đủ 5 bẫy; `python tinh_chat_sap_xep.py` in đúng kịch bản; `pytest -q` xanh cả 11 test có sẵn.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tạo `nghien_cuu.py`: trên 200 bộ (hạt giống 23), với mỗi hàm trong năm hàm, đếm số bộ bị **bộ tính chất** bắt và số bộ bị **đối chiếu với `sorted(orders, key=...)`** bắt. Lặp lại với giá trị đơn từ 1 đến 1.000 thay cho 1 đến 3. Ghi phiên bản Python.
- Lỗi nào chỉ bộ tính chất bắt được, lỗi nào cả hai cách đều bắt? Khi giá trị lấy từ 1 đến 1.000, bản lỗi nào gần như "biến mất" khỏi cả hai cách, vì sao?
- Tài liệu Python nói gì về tính ổn định của `sorted`? Vì sao điều đó quan trọng khi dùng `sorted` làm bản đối chứng? Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex19`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-19 rồi chép các tệp vào kho: `tinh_chat_sap_xep.py`, `test_tinh_chat_sap_xep.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `tinh_chat_sap_xep.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số liệu phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
