# Thống kê hàng trăm nghìn lượt chấm sao trên Lazada

### 1. Bối cảnh & Vấn đề

![Sản phẩm có 300.000 lượt chấm sao; trang thống kê phải xếp, tìm trung vị và vẽ biểu đồ trong chưa tới một giây.](minh_hoa.png)

*Sản phẩm có 300.000 lượt chấm sao; trang thống kê phải xếp, tìm trung vị và vẽ biểu đồ trong chưa tới một giây.*

Bạn là kỹ sư phần mềm phụ trách trang **thống kê đánh giá** của Lazada.

Mỗi sản phẩm bán chạy có hàng trăm nghìn **lượt chấm sao**, mỗi lượt là một số nguyên từ 1 đến 5. Trang thống kê cần: list các lượt đã xếp tăng dần (để xuất báo cáo), **trung vị** số sao, và **biểu đồ** số lượt từng mức. Dữ liệu được gom từ ứng dụng cũ nên lẫn giá trị sai: `0`, `6`, chuỗi `"5"`, số thực `4.0`, và cả `True` (trong Python, `True` bằng 1, nhưng đây là lỗi ghi dữ liệu, không phải 1 sao).

Lesson 04 cho thấy cả ba thuật toán đã học đều cỡ n² phép so sánh với dữ liệu xáo trộn: 300.000 lượt là hàng chục tỉ phép so sánh, không thể chờ được. Nhưng dữ liệu ở đây có một tính chất đặc biệt: **chỉ có 5 giá trị khác nhau**. Bạn phụ trách trọn tính năng và phải tận dụng tính chất này. Không dùng `sort()`, `sorted()`, `count()`, `collections` trong `thong_ke_sao.py`. Hàm `is_valid` có sẵn.

### 2. Yêu cầu nghiệp vụ

**2.1. `invalid_entries(ratings)`**: một dòng cho mỗi giá trị sai, theo thứ tự, dạng `Vị trí 4: 6 không hợp lệ`, `Vị trí 7: '5' không hợp lệ` (giá trị in bằng `%r`).

**2.2. `sort_ratings(ratings)`**: list **mới** gồm các lượt hợp lệ, tăng dần; không sửa `ratings`.

**2.3. `median_rating(ratings)`**: với m lượt hợp lệ, trả về lượt ở vị trí `(m - 1) // 2` của list đã xếp (m chẵn thì lấy lượt giữa bên trái); không có lượt hợp lệ thì `Chưa có đánh giá`.

**2.4. `histogram(ratings)`**: năm dòng từ 5 sao xuống 1 sao, dạng `5 sao: 4 (44.4%)`: số lượt và phần trăm trên số lượt **hợp lệ**, một chữ số thập phân; không có lượt hợp lệ thì mọi phần trăm là `0.0%`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Giá trị sai kiểu.** `"5"`, `4.0`, `True` không hợp lệ dù "trông giống" số sao; `0`, `6`, `-3` ngoài khoảng.

**Bẫy 2 — Không có lượt hợp lệ.** `[]`, `[0, "4"]`: trung vị là `Chưa có đánh giá`, biểu đồ không được chia cho 0.

**Bẫy 3 — Số lượt chẵn.** `[5, 1, 3, 4]` có trung vị 3 (lượt giữa bên trái của `[1, 3, 4, 5]`).

**Bẫy 4 — Không sửa dữ liệu nguồn.** Sau mọi lời gọi, `ratings` giữ nguyên cả thứ tự lẫn giá trị sai.

**Bẫy 5 — 300.000 lượt.** `sort_ratings` và `median_rating` cùng chạy trên 300.000 lượt phải xong trong **1 giây**.

**Kịch bản chạy thử.** Chạy `python thong_ke_sao.py` phải in ra đúng:

```plaintext
[1, 2, 3, 4, 4, 5, 5, 5, 5]
['Vị trí 4: 6 không hợp lệ', "Vị trí 7: '5' không hợp lệ", 'Vị trí 9: True không hợp lệ']
Trung vị: 4
5 sao: 4 (44.4%)
4 sao: 2 (22.2%)
3 sao: 1 (11.1%)
2 sao: 1 (11.1%)
1 sao: 1 (11.1%)
Trung vị khi chưa có: Chưa có đánh giá | 5 sao: 0 (0.0%)
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của bốn hàm, trong trường hợp thường và trong từng bẫy.
- Thiết kế: dùng tính chất "chỉ có 5 giá trị" thế nào để xếp mà **không so sánh hai lượt với nhau**? Giải thuật `sort_ratings` từng bước và lưu đồ; minh họa trên kịch bản chạy thử.
- Tìm trung vị mà không cần dựng cả list đã xếp: giải thuật từng bước, chạy tay trên kịch bản.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi và kết quả chạy thật.
- Độ phức tạp thời gian và bộ nhớ phụ của từng hàm. Vì sao kết quả "cỡ n² phép so sánh" của Lesson 04 không áp dụng ở đây?

**(2) Triển khai code**

- Viết thân các hàm trong `thong_ke_sao.py`. Không đổi tên, tham số, thông báo; hàm ghi "Có sẵn" giữ nguyên; được thêm hàm phụ.
- Không dùng `sort()`, `sorted()`, `count()`, `collections` trong `thong_ke_sao.py`.
- Xử lý đủ 5 bẫy; `python thong_ke_sao.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ quyết định độ phức tạp.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu tên gọi và giới hạn của cách sắp xếp bạn vừa dùng (gợi ý: tìm "counting sort"): khi nào dùng được, khi nào không (giá sản phẩm từ 1 đến 50 triệu đồng thì sao?).
- Tạo `nghien_cuu.py`: đo bằng `timeit` ba cách xếp: Insertion sort, cách của bạn, `sorted()`, với n = 2.000 và 4.000 lượt; rồi so cách của bạn với `sorted()` trên 1.000.000 lượt. Khi n gấp đôi, thời gian mỗi cách tăng bao nhiêu?
- Kết luận gửi nhóm và ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex19`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-19 rồi chép các tệp vào kho: `thong_ke_sao.py`, `test_thong_ke_sao.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `thong_ke_sao.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
