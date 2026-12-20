# Ô "Sắp xếp theo" trên màn hình tìm chuyến FUTA

### 1. Bối cảnh & Vấn đề

![Khách đổi tiêu chí sắp xếp liên tục; các chuyến bằng nhau phải giữ thứ tự mở bán, kể cả với hàng nghìn chuyến.](minh_hoa.png)

*Khách đổi tiêu chí sắp xếp liên tục; các chuyến bằng nhau phải giữ thứ tự mở bán, kể cả với hàng nghìn chuyến.*

Bạn là kỹ sư phần mềm trong nhóm tìm chuyến của ứng dụng FUTA Bus Lines (xe Phương Trang).

Màn hình kết quả tìm chuyến có ô **"Sắp xếp theo"** với ba lựa chọn: giá tăng, giờ sớm, đánh giá cao. Mỗi chuyến là tuple `(mã chuyến, giờ khởi hành, giá, điểm đánh giá)`; list chuyến đến từ máy chủ **theo thứ tự mở bán**. Tuyến đông như TP.HCM – Đà Lạt có hàng nghìn chuyến trong mùa cao điểm, và đội nền tảng muốn kiểm soát từng bước xếp (chạy cả trên thiết bị bán vé ở bến), nên nhóm **tự viết Merge sort**, không dùng `sort()`, `sorted()`.

Quy định hiển thị: các chuyến **bằng nhau theo tiêu chí** đang chọn giữ **thứ tự mở bán** (khách quen đã thấy thứ tự này ở màn hình trước). Vì vậy cách xếp phải **ổn định** (Lesson 04).

Trước đây nhóm dùng Insertion sort. Ở tuyến 300 chuyến, ứng dụng vẫn nhanh; nhưng tuần cao điểm Tết, tuyến TP.HCM – Đà Lạt có hơn 20.000 lượt chuyến (gồm cả chuyến tăng cường của mọi bến) và màn hình kết quả treo vài giây mỗi lần khách đổi tiêu chí. Lesson 03 đã cho thấy Merge sort chỉ cần cỡ n log n phép so sánh, nên nhóm chuyển sang Merge sort. Kèm theo, nhóm muốn sửa một lỗi cũ: khi khách chọn "đánh giá cao", bản cũ xếp tăng rồi đảo ngược list, làm các chuyến bằng điểm hiện theo thứ tự ngược với thứ tự mở bán.

### 2. Yêu cầu nghiệp vụ

**2.1. `merge_sort_by(items, key)`**: Merge sort theo hàm `key` (Lesson 02), trả list mới xếp tăng theo `key(phần tử)`, ổn định, không sửa `items`.

**2.2. `sort_trips(trips, criterion)`**: tiêu chí qua `normalize` (có sẵn) rồi tra trong `CRITERIA` (có sẵn, tên tiêu chí → vị trí cột trong tuple). `giá tăng` và `giờ sớm` xếp tăng theo cột; `đánh giá cao` xếp **giảm** theo điểm. Trả list mới, hoặc thông báo:

```plaintext
Tiêu chí không hợp lệ: mới nhất
```

**2.3. `summary(trips, criterion)`**: dòng hiển thị `<tiêu chí đã chuẩn hóa>: <mã>, <mã>, ...`; tiêu chí sai trả đúng thông báo của 2.2; list rỗng trả `Không có chuyến`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Tiêu chí viết khác kiểu.** `"  Giờ Sớm "` và `"giờ sớm"` là một tiêu chí; dòng hiển thị in tên đã chuẩn hóa. Thông báo lỗi cũng in tên đã chuẩn hóa: `" Rẻ "` → `Tiêu chí không hợp lệ: rẻ`.

**Bẫy 2 — Bằng nhau giữ thứ tự mở bán.** FT105 và FT108 cùng 290 nghìn, FT105 mở bán trước nên đứng trước. Ba chuyến cùng 4.6 điểm giữ thứ tự FT105, FT103, FT110. Chiều **giảm** của `đánh giá cao` cũng không được đảo thứ tự các chuyến bằng điểm.

**Bẫy 3 — Không sửa dữ liệu.** Sau mọi lời gọi, list chuyến giữ nguyên thứ tự mở bán; kết quả là list mới.

**Bẫy 4 — Rỗng và một chuyến.** List rỗng in `Không có chuyến`; list một chuyến trả list mới chứa đúng chuyến đó.

**Bẫy 5 — Dữ liệu lớn.** 20.000 chuyến, `sort_trips(trips, "giá tăng")` xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python bo_sap_xep.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
giá tăng: FT101, FT103, FT110, FT105, FT108, FT102
giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105
đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110
Tiêu chí không hợp lệ: mới nhất
Không có chuyến
List gốc: FT105, FT101, FT108, FT103, FT102, FT110
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Giải thuật `merge_sort_by` từng bước (B1, B2, …) và lưu đồ; chỉ ra dòng nào bảo đảm tính ổn định.
- Thiết kế chiều giảm cho `đánh giá cao` mà vẫn ổn định: so sánh cách đổi dấu khóa với cách xếp tăng rồi đảo ngược list kết quả (chạy tay trên ba chuyến 4.6 điểm).
- Vẽ cây chia và các lần trộn khi xếp sáu chuyến của kịch bản theo `giá tăng`.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp thời gian và bộ nhớ phụ của `sort_trips` theo n chuyến; ước lượng số phép so sánh với n = 20.000 và so với Insertion sort ở trường hợp xấu nhất.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `bo_sap_xep.py`. Không đổi tên, tham số, thông báo; hàm ghi "Có sẵn" và `CRITERIA` giữ nguyên; được thêm hàm phụ.
- Không dùng `sort()`, `sorted()`, `reverse()` hay lát cắt `[::-1]`.
- Xử lý đủ 5 bẫy ở mục 3; `python bo_sap_xep.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ bảo đảm tính ổn định.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex09`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-09 rồi chép các tệp vào kho: `bo_sap_xep.py`, `test_bo_sap_xep.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `bo_sap_xep.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
