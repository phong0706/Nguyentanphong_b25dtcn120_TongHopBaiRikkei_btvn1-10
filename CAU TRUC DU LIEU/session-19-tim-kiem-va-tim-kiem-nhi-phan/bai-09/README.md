# Đối soát hàng loạt mã vận đơn cuối ca ở bưu cục GHN

### 1. Bối cảnh & Vấn đề

![Cuối ca, nhân viên dán hàng nghìn mã cần đối soát; hệ thống tra từng mã và in báo cáo số bước.](minh_hoa.png)

*Cuối ca, nhân viên dán hàng nghìn mã cần đối soát; hệ thống tra từng mã và in báo cáo số bước.*

Bạn là kỹ sư phần mềm trong nhóm ứng dụng bưu cục của Giao Hàng Nhanh (GHN).

Cuối ca, bưu cục cần **đối soát hàng loạt**: nhân viên dán vào ô tra cứu một danh sách mã vận đơn (từ phiếu bàn giao của tài xế, từ email của shop), hệ thống tra từng mã trên list mã giao trong ngày và in báo cáo. Bưu cục lớn có tới 100.000 mã mỗi ngày, mỗi lần đối soát có thể dán 10.000 mã, nên nhóm dùng **tìm kiếm nhị phân có đếm bước** (Lesson 02) thay cho tìm tuần tự. Báo cáo cũng in tổng số bước của hai cách để trưởng bưu cục thấy lợi ích.

Tìm kiếm nhị phân chỉ đúng khi list **tăng dần**. List mã giao trong ngày có lúc được nạp tay từ tệp Excel, đã có ngày bị đảo hai dòng hoặc trùng một mã. Khi đó tìm nhị phân trả "không có" cho kiện đang nằm trong kho mà không báo lỗi gì, và nhân viên đã ký nhầm biên bản thất lạc. Nhóm quyết định kiểm tra list **một lần** khi nạp (Lesson 01): list không tăng ngặt thì không tra gì cả, chỉ in thông báo để nhân viên nạp lại tệp.

### 2. Yêu cầu nghiệp vụ

**2.1. `is_strictly_sorted(codes)`**: `True` nếu mỗi mã nhỏ hơn hẳn mã đứng sau (tăng dần, không trùng). List rỗng hoặc một mã là hợp lệ.

**2.2. `find_code(codes, code)`**: tìm nhị phân, trả `(vị trí, số bước)` hoặc `(None, số bước)`; số bước là số lần xét `codes[mid]`, kể cả lần tìm thấy.

**2.3. `lookup_report(codes, queries)`**: trả list dòng báo cáo.

- List mã không tăng ngặt: trả đúng một dòng `Danh sách mã chưa xếp tăng dần hoặc có mã trùng`.
- Mỗi mã cần tra qua `normalize` (có sẵn). Mã rỗng sau chuẩn hóa in `(trống): bỏ qua` và không tính là một lượt.
- Dòng mỗi lượt: `GH10021: vị trí 0, 3 bước` hoặc `GH10100: không có, 3 bước`.
- Dòng cuối: `Tổng: <số lượt> lượt, <tổng bước nhị phân> bước nhị phân, <tổng bước tuần tự> bước tuần tự`. Số bước tuần tự của một lượt là `vị trí + 1` nếu có, `len(codes)` nếu không có (đếm như `linear_search_dem` của Lesson 01, không cần chạy tuần tự thật).

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Mã viết khác kiểu.** `" gh10021 "` và `"GH10021"` là một mã; dòng báo cáo in mã đã chuẩn hóa.

**Bẫy 2 — List sai thứ tự hoặc trùng.** `["GH10047", "GH10021"]` và `["GH10021", "GH10021"]` đều chỉ trả dòng thông báo, không tra mã nào.

**Bẫy 3 — Rỗng.** List mã rỗng: mọi lượt là `không có, 0 bước`. Danh sách tra rỗng: chỉ có dòng tổng với 0 lượt.

**Bẫy 4 — Biên của tìm nhị phân.** Mã đầu, mã cuối, mã nhỏ hơn hoặc lớn hơn mọi mã đều cho kết quả và số bước đúng.

**Bẫy 5 — Dữ liệu lớn.** 100.000 mã, 10.000 lượt tra: xong trong **2 giây**, mỗi lượt không quá 17 bước.

**Kịch bản chạy thử.** Chạy `python tra_cuu_hang_loat.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
GH10088: vị trí 3, 1 bước
GH10021: vị trí 0, 3 bước
GH10230: vị trí 7, 4 bước
GH10100: không có, 3 bước
(trống): bỏ qua
Tổng: 4 lượt, 11 bước nhị phân, 21 bước tuần tự
['Danh sách mã chưa xếp tăng dần hoặc có mã trùng']
['Danh sách mã chưa xếp tăng dần hoặc có mã trùng']
['GH10021: không có, 0 bước', 'Tổng: 1 lượt, 0 bước nhị phân, 0 bước tuần tự']
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Giải thuật `find_code` từng bước (B1, B2, …) và lưu đồ; chạy tay khi tra `GH10230` trên kịch bản.
- Giải thích vì sao kiểm tra thứ tự một lần khi nạp, không kiểm tra trong từng lượt tra: chi phí mỗi cách với n mã và q lượt.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp của `lookup_report` theo n mã và q lượt; so tổng bước nhị phân với tuần tự khi n = 100.000, q = 10.000 (ước lượng).

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `tra_cuu_hang_loat.py`. Không đổi tên, tham số, thông báo; hàm ghi "Có sẵn" giữ nguyên; được thêm hàm phụ.
- Không dùng `in` trên list, `index()`, `set`, `dict` hay module `bisect` để tìm mã; tìm bằng nhị phân tự viết.
- Xử lý đủ 5 bẫy ở mục 3; `python tra_cuu_hang_loat.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ đếm bước và chỗ kiểm tra thứ tự.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex09`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-09 rồi chép các tệp vào kho: `tra_cuu_hang_loat.py`, `test_tra_cuu_hang_loat.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `tra_cuu_hang_loat.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
