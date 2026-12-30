# Chọn tải trọng xe trung chuyển nhỏ nhất ở kho tổng GHN

### 1. Bối cảnh & Vấn đề

![Kiện lên xe theo thứ tự băng chuyền; ban điều phối cần xe nhỏ nhất chở hết trong số chuyến cho phép.](minh_hoa.png)

*Kiện lên xe theo thứ tự băng chuyền; ban điều phối cần xe nhỏ nhất chở hết trong số chuyến cho phép.*

Bạn là kỹ sư phần mềm trong nhóm vận tải của Giao Hàng Nhanh (GHN).

Xe trung chuyển chở kiện từ kho tổng tới bưu cục **theo đúng thứ tự** trên băng chuyền (thứ tự đã tối ưu cho việc dỡ hàng, không được đảo). Mỗi chuyến, nhân viên xếp kiện lần lượt lên xe; kiện tiếp theo làm xe vượt **tải trọng** thì chuyến đó khởi hành và kiện này sang chuyến sau. Ban điều phối cho phép tối đa `max_trips` chuyến mỗi ca và cần chọn **xe có tải trọng nhỏ nhất** đủ chở hết (thuê xe lớn tốn tiền).

Quan sát then chốt: tải trọng càng lớn thì số chuyến **không tăng**. Vì vậy trên trục tải trọng từ khối lượng kiện nặng nhất tới tổng khối lượng, điều kiện "chở hết trong `max_trips` chuyến" có dạng *sai, sai, …, sai, đúng, đúng, …, đúng*. Tải trọng cần tìm là **vị trí đầu tiên điều kiện đúng**: đúng ý tưởng vị trí chèn của Lesson 04, chỉ khác là "phần tử" ở vị trí `mid` được **tính** bằng một lần mô phỏng xếp kiện thay vì đọc từ list. Thử lần lượt từng tải trọng thì quá chậm khi tổng khối lượng tới hàng chục triệu kg. Bản thử nghiệm đầu tiên của nhóm làm đúng như vậy và chạy hơn nửa giờ cho một ca; ban điều phối cần kết quả trong vài giây để kịp gọi xe trước giờ xuất kho.

### 2. Yêu cầu nghiệp vụ

**2.1. `trips_needed(weights, capacity)`**: số chuyến khi xếp lần lượt với tải trọng `capacity` (giả định mọi kiện không nặng hơn `capacity`).

**2.2. `min_capacity(weights, max_trips)`**: trả tuple `(tải trọng nhỏ nhất, số lần gọi trips_needed)`. Tìm nhị phân trên đoạn `[max(weights), sum(weights)]`. Dữ liệu sai trả đúng từng chữ, kiểm tra theo thứ tự:

```plaintext
Không có kiện
Số chuyến không hợp lệ: 0
Khối lượng không hợp lệ: 0
```

**2.3. `plan(weights, capacity)`**: list các chuyến, mỗi chuyến là list khối lượng theo thứ tự xếp. Ban điều phối in kế hoạch này cho nhân viên kho để biết kiện nào lên chuyến nào; tổng mỗi chuyến không vượt tải trọng.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Đoạn tìm.** Tải trọng nhỏ hơn kiện nặng nhất không bao giờ hợp lệ; tải trọng bằng tổng khối lượng luôn chở hết trong 1 chuyến. Đoạn tìm sai (bắt đầu từ 0 hoặc 1) làm `trips_needed` sai nghĩa.

**Bẫy 2 — Đúng nhỏ nhất.** Với kết quả `c`: chở hết trong `max_trips` chuyến, và `c - 1` thì không (trừ khi `c` là kiện nặng nhất). Không dừng ngay ở lần đầu điều kiện đúng.

**Bẫy 3 — Nhiều chuyến hơn số kiện.** `max_trips` lớn hơn hoặc bằng số kiện: kết quả là kiện nặng nhất.

**Bẫy 4 — Dữ liệu sai.** List rỗng, số chuyến không dương, kiện không dương: trả thông báo, không tìm.

**Bẫy 5 — Dữ liệu lớn.** 100.000 kiện, 250 chuyến: xong trong **2 giây**; số lần gọi `trips_needed` không quá số bit của tổng khối lượng cộng 1.

**Kịch bản chạy thử.** Chạy `python tai_trong_xe.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
3 chuyến -> (49, 7)
1 chuyến -> (108, 7)
8 chuyến -> (30, 6)
10 chuyến -> (30, 6)
Kế hoạch: [[12, 7, 30], [8, 15, 22], [5, 9]]
Không có kiện | Số chuyến không hợp lệ: 0 | Khối lượng không hợp lệ: 0
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Giải thích bằng lời vì sao số chuyến không tăng khi tải trọng tăng, và vì sao điều đó cho phép tìm nhị phân. Lập bảng `trips_needed(weights, c)` của kịch bản với c = 30, 40, 48, 49, 60, 108.
- Giải thuật `min_capacity` từng bước (B1, B2, …) và lưu đồ; ghi rõ câu bất biến của vòng lặp. Chạy tay với `max_trips = 3`: ghi `lo`, `hi`, `mid`, số chuyến và quyết định mỗi vòng.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp theo n kiện và S tổng khối lượng; so với thử lần lượt từng tải trọng.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `tai_trong_xe.py`. Không đổi tên, tham số, thông báo; được thêm hàm phụ.
- Tìm nhị phân tự viết trên đoạn tải trọng; không thử lần lượt; không đảo thứ tự kiện; không dùng module `bisect`.
- Xử lý đủ 5 bẫy ở mục 3; `python tai_trong_xe.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ ghi kết quả và thu hẹp đoạn.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex14`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-14 rồi chép các tệp vào kho: `tai_trong_xe.py`, `test_tai_trong_xe.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `tai_trong_xe.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
