# Gán đơn cho bưu cục gần nhất dọc quốc lộ 1A của GHN

### 1. Bối cảnh & Vấn đề

![Đơn ven quốc lộ phải về bưu cục gần nhất; chỉ cần so hai bưu cục hai bên vị trí chèn.](minh_hoa.png)

*Đơn ven quốc lộ phải về bưu cục gần nhất; chỉ cần so hai bưu cục hai bên vị trí chèn.*

Bạn là kỹ sư phần mềm trong nhóm mạng lưới bưu cục của Giao Hàng Nhanh (GHN).

Dọc quốc lộ 1A từ TP.HCM đi Đồng Nai, GHN có các bưu cục đặt ở những cột **km** khác nhau. Mỗi bưu cục là tuple `(km, tên)`; list bưu cục **đã xếp tăng dần theo km**. Đơn của khách sống ven quốc lộ có km giao hàng; hệ thống phải gán đơn cho **bưu cục gần nhất** để tài xế đi ít nhất. Bộ phận mở rộng mạng lưới cũng cần biết các bưu cục **trong bán kính** quanh một km để quyết định có mở thêm điểm không.

Ý tưởng: gần km `x` nhất chỉ có thể là bưu cục ngay **trước** hoặc ngay **sau** vị trí chèn của `x` (Lesson 04). Tìm vị trí chèn tốn khoảng log n bước, rồi so **hai ứng viên**, thay vì duyệt mọi bưu cục. Bản cũ duyệt mọi bưu cục cho mỗi đơn và chọn bưu cục đầu tiên có khoảng cách nhỏ hơn hẳn; khi mạng lưới mở rộng ra cả nước với hàng chục nghìn điểm, việc gán đơn buổi sáng kéo dài hàng chục phút, xe xuất kho trễ.

### 2. Yêu cầu nghiệp vụ

**2.1. `nearest(posts, km)`**: tuple `(tên, khoảng cách)` của bưu cục gần nhất; cách đều hai bưu cục thì chọn bưu cục có **km nhỏ hơn** (gần TP.HCM, xe tải đi về thuận hơn). List rỗng trả `None`.

**2.2. `within(posts, km, radius)`**: list tên bưu cục có km trong đoạn `[km − radius, km + radius]`, **gồm cả hai biên**, theo km tăng dần. Bán kính âm trả `Bán kính không hợp lệ: -1`.

**2.3. `assign(posts, orders)`**: `orders` là list `(mã đơn, km)`. Mỗi đơn một dòng `GH302 -> Dĩ An (2 km)` (khoảng cách in bằng định dạng `:g`); km âm in `GH306 -> km không hợp lệ: -3.0`; chưa có bưu cục nào in `GH307 -> Chưa có bưu cục`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Trước bưu cục đầu, sau bưu cục cuối.** Vị trí chèn bằng 0 hoặc bằng `len(posts)`: chỉ có một ứng viên; không được đọc `posts[-1]` khi vị trí chèn là 0 (trong Python `posts[-1]` là bưu cục **cuối**, không báo lỗi).

**Bẫy 2 — Đúng km bưu cục, cách đều.** Đơn ở đúng km 31.5 gán Biên Hòa, khoảng cách 0. Đơn ở km 29.5 cách Dĩ An và Biên Hòa đều 2 km: chọn Dĩ An.

**Bẫy 3 — Biên bán kính.** Bưu cục đúng biên `km ± radius` được tính; bán kính 0 chỉ lấy bưu cục đúng km; bán kính âm trả thông báo.

**Bẫy 4 — Dữ liệu sai, list rỗng.** km âm, list bưu cục rỗng in đúng dòng; không sửa list vào.

**Bẫy 5 — Dữ liệu lớn.** 20.000 bưu cục, mỗi lần `nearest` không duyệt mọi bưu cục (300 lần phải xong trong **2 giây**, kể cả bước lấy list km).

**Kịch bản chạy thử.** Chạy `python buu_cuc_gan_nhat.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
GH301 -> Thủ Đức (7 km)
GH302 -> Dĩ An (2 km)
GH303 -> Biên Hòa (0 km)
GH304 -> Trảng Bom (10 km)
GH305 -> Dầu Giây (45 km)
GH306 -> km không hợp lệ: -3.0
['Dĩ An', 'Biên Hòa']
['Biên Hòa']
Bán kính không hợp lệ: -1
['GH307 -> Chưa có bưu cục']
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Chứng minh bằng lời: bưu cục gần nhất chỉ có thể là `posts[i − 1]` hoặc `posts[i]` với `i` là vị trí chèn của km. Lập bảng `i` và hai ứng viên cho sáu đơn của kịch bản.
- Giải thuật `nearest` từng bước và lưu đồ; chỉ ra dòng bảo đảm quy tắc cách đều và dòng chặn đọc nhầm `posts[-1]`.
- Chọn `bisect_left` hay `bisect_right` cho hai biên của `within` và giải thích bằng quy ước "gồm cả hai biên".
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp theo n bưu cục và m đơn. Nhận xét: dựng list km trong mỗi lần gọi tốn bao nhiêu? Đề xuất cách tránh khi gán hàng trăm nghìn đơn.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `buu_cuc_gan_nhat.py`. Không đổi tên, tham số, thông báo; được thêm hàm phụ.
- Tìm bằng `bisect` rồi so tối đa hai ứng viên; không duyệt mọi bưu cục, không dùng `min` trên cả list; không sửa list vào.
- Xử lý đủ 5 bẫy ở mục 3; `python buu_cuc_gan_nhat.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ chọn ứng viên và chỗ xử lý cách đều.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex16`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-16 rồi chép các tệp vào kho: `buu_cuc_gan_nhat.py`, `test_buu_cuc_gan_nhat.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `buu_cuc_gan_nhat.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
