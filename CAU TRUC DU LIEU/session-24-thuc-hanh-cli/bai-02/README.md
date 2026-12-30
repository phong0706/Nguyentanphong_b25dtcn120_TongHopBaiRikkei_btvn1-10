# Công cụ kiểm tra nhóm biên của bảng test ở Pharmacity

### 1. Bối cảnh & Vấn đề

![Bảng test của hàm tìm mức giá ở Pharmacity còn thiếu nhiều nhóm biên](minh_hoa.png)

*Bảng test của hàm tìm mức giá ở Pharmacity còn thiếu nhiều nhóm biên*

Ứng dụng của chuỗi nhà thuốc **Pharmacity** có hàm tìm **vị trí đầu tiên** của một mức giá trong bảng giá đã xếp tăng dần. Hàm từng trả sai khi bảng giá rỗng và khi mức giá nằm ở cuối bảng, dù bảng test lúc đó "xanh".

Anh Hùng đặt quy định mới: bảng test của hàm tìm kiếm chỉ được duyệt khi phủ đủ **sáu nhóm biên**: rỗng, một phần tử, trùng nhau, ở đầu, ở cuối, không có. Đọc bằng mắt từng dòng test thì chậm và dễ sót.

Bạn xây dựng **"Pharmacity Boundary Check CLI"**: xếp mỗi dòng test vào các nhóm biên và báo nhóm còn thiếu.

### 2. Yêu cầu nghiệp vụ

Một dòng test là `(bảng giá, mức giá cần tìm)`, giá tính bằng nghìn đồng. Quy tắc xếp nhóm của `groups_of` (một dòng có thể thuộc nhiều nhóm, luôn trả theo thứ tự của `GROUPS`):

| Nhóm | Điều kiện |
|---|---|
| rỗng | bảng giá không có giá nào (khi đó không xét nhóm khác) |
| một phần tử | bảng giá có đúng một giá |
| trùng nhau | mức giá cần tìm xuất hiện từ hai lần |
| ở đầu, ở cuối | bảng có từ hai giá và giá đầu (giá cuối) bằng mức giá cần tìm |
| không có | bảng có ít nhất một giá và mức giá cần tìm không có trong bảng |

- **Chức năng 1 — Xem bảng test**: mỗi dòng `<k>. <bảng giá> tìm <mức giá> | <các nhóm>` (không thuộc nhóm nào thì ghi `thường`), cuối cùng `Có <n> dòng test`.

- **Chức năng 2 — Thêm dòng test**: nhập `<các giá> ; <mức giá>` (mỗi số từ 0 đến 999, tối đa 20 giá, đã xếp tăng dần, bảng giá được để trống). In `Đã thêm dòng <k>: <dòng test>`.

- **Chức năng 3 — Xem nhóm biên còn thiếu**: in `Còn thiếu <m>/6 nhóm biên: <các nhóm>` hoặc `Bảng test đã phủ đủ 6 nhóm biên`.

- **Chức năng 4 — Xóa dòng test** theo số thứ tự: in `Đã xóa: <dòng test>`; bảng trống thì in `Bảng test đang trống`.

- **Chức năng 5 — Thoát**: in `Bảng có <n> dòng test, còn thiếu <m> nhóm biên. Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Dòng test có dạng: các giá ; mức giá cần tìm`, `Giá phải là số nguyên từ 0 đến 999: <chữ đã nhập>`, `Bảng giá có tối đa 20 giá`, `Bảng giá phải xếp tăng dần`, `Số thứ tự phải từ 1 đến <n>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== PHARMACITY - NHÓM BIÊN CỦA BẢNG TEST =====
1. Xem bảng test
2. Thêm dòng test
3. Xem nhóm biên còn thiếu
4. Xóa dòng test
5. Thoát
Chọn chức năng (1-5): 1
1. [12, 25, 25, 40] tìm 25 | trùng nhau
2. [12, 25, 40] tìm 25 | thường
3. [12, 25, 40] tìm 30 | không có
Có 3 dòng test

[menu chính]
Chọn chức năng (1-5): 3
Còn thiếu 4/6 nhóm biên: rỗng, một phần tử, ở đầu, ở cuối

[menu chính]
Chọn chức năng (1-5): 2
Dòng test (các giá ; mức giá cần tìm): ; 20
Đã thêm dòng 4: [] tìm 20 | rỗng

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Bảng giá rỗng.** Dòng `; 20` hợp lệ và chỉ thuộc nhóm `rỗng`, không tính thêm `không có`.

**Bẫy 2 — Một phần tử.** `15 ; 15` thuộc `một phần tử`, không tính `ở đầu`, `ở cuối`; `15 ; 9` thuộc `một phần tử` và `không có`.

**Bẫy 3 — Một dòng nhiều nhóm.** `15 15 30 ; 15` thuộc cả `trùng nhau` và `ở đầu`.

**Bẫy 4 — Xóa làm thiếu lại.** Xóa dòng duy nhất của một nhóm thì nhóm đó trở lại danh sách thiếu.

**Bẫy 5 — Dữ liệu sai.** Bảng giá chưa xếp, thiếu dấu chấm phẩy, số thứ tự ngoài bảng: báo lỗi, bảng không đổi.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Bảng xếp nhóm cho 8 dòng test tự chọn, có bảng rỗng, một phần tử, một dòng thuộc ba nhóm.
- Với mỗi nhóm biên: một lỗi lập trình mà nhóm đó thường làm lộ ra ở hàm tìm vị trí đầu tiên.
- Vì sao một bảng test nhiều dòng "thường" vẫn chưa đủ tin; Big-O của `missing_groups` theo số dòng test.

**(2) Triển khai code**

- Viết các hàm trong `nhom_bien.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session24_TH02`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-24-thuc-hanh-cli/bai-02 rồi chép các tệp vào kho: `nhom_bien.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
