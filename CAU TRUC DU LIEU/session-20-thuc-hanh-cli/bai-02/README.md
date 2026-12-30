# Hệ thống tra lịch khám theo bác sĩ của Bệnh viện Tâm Anh

### 1. Bối cảnh & Vấn đề

![Điều dưỡng Tâm Anh tra lịch khám của một bác sĩ](minh_hoa.png)

*Điều dưỡng Tâm Anh tra lịch khám của một bác sĩ*

Lịch khám trong ngày của **Bệnh viện Tâm Anh** **xếp theo mã bác sĩ rồi theo giờ**, nên các lượt của một bác sĩ nằm liền nhau. Điều dưỡng cần tra nhanh **mọi lượt khám của một bác sĩ** để báo bệnh nhân, và thêm lượt khám mới vào đúng chỗ.

Bản cũ gặp một lượt của bác sĩ là dừng, rồi đi ngược, đi xuôi từng dòng để gom các lượt còn lại: chậm với bác sĩ đông bệnh nhân, có lúc sót lượt đầu. Đội kỹ thuật yêu cầu dùng **hai lần tìm kiếm nhị phân** (Session 19): tìm **vị trí đầu tiên** của bác sĩ và **vị trí ngay sau lượt cuối**; số lượt khám là hiệu hai vị trí.

Bạn xây dựng module **"Tâm Anh Visit Lookup CLI"**.

### 2. Yêu cầu nghiệp vụ

Dữ liệu mẫu `make_visits()` gồm 8 lượt `(mã bác sĩ, giờ, mã bệnh nhân)` đã xếp. Mã bác sĩ dạng `BS` và 3 chữ số, mã bệnh nhân dạng `BN` và 4 chữ số, không phân biệt hoa thường. Giờ khám `HH:MM` từ 07:00 đến 17:00 (`check_time` có sẵn).

- **Chức năng 1 — Xem lịch khám**: mỗi dòng `<vị trí>. <bác sĩ> | <giờ> | <bệnh nhân>`, vị trí từ 0.

- **Chức năng 2 — Tra lượt khám của bác sĩ**: in các lượt (giữ vị trí trong lịch) và `<bác sĩ>: <k> lượt khám, từ vị trí <i> đến <j>`; nếu chưa có: `<bác sĩ>: chưa có lượt khám (vị trí chèn <i>)`.

- **Chức năng 3 — Thêm lượt khám**: nhập bác sĩ, giờ, bệnh nhân; chèn đúng chỗ theo (bác sĩ, giờ), in `Đã thêm <bác sĩ> lúc <giờ> ở vị trí <i>`.

- **Chức năng 4 — Thoát**: in `Lịch có <n> lượt khám. Tạm biệt!`.

Thông báo lỗi (in sau `Lỗi: `): `Mã bác sĩ phải có dạng BS và 3 chữ số`, `Mã bệnh nhân phải có dạng BN và 4 chữ số`, `Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00`, `Bác sĩ <mã> đã có lịch lúc <giờ>`.

Màn hình mẫu (đoạn đầu; phím gõ vào hiện sau dấu hai chấm, `[menu chính]` là menu được in lại):

```plaintext
===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====
1. Xem lịch khám
2. Tra lượt khám của bác sĩ
3. Thêm lượt khám
4. Thoát
Chọn chức năng (1-4): 1
0. BS101 | 08:00 | BN2001
1. BS101 | 09:30 | BN2005
2. BS104 | 08:30 | BN2002
3. BS104 | 10:00 | BN2006
4. BS104 | 14:00 | BN2009
5. BS108 | 07:30 | BN2003
6. BS112 | 08:00 | BN2004
7. BS112 | 13:30 | BN2008

[menu chính]
Chọn chức năng (1-4): 2
Mã bác sĩ: BS104
2. BS104 | 08:30 | BN2002
3. BS104 | 10:00 | BN2006
4. BS104 | 14:00 | BN2009
BS104: 3 lượt khám, từ vị trí 2 đến 4

[menu chính]
Chọn chức năng (1-4): 2
Mã bác sĩ: bs101
0. BS101 | 08:00 | BN2001
1. BS101 | 09:30 | BN2005
BS101: 2 lượt khám, từ vị trí 0 đến 1

[menu chính]
Chọn chức năng (1-4): 2
Mã bác sĩ: BS105
BS105: chưa có lượt khám (vị trí chèn 5)

[... các lượt sau: thêm dữ liệu sai, nhập menu sai, thoát ...]
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Nhiều lượt liền nhau.** `BS104` có 3 lượt (vị trí 2 đến 4): vị trí đầu phải là 2, không phải lượt bất kỳ gặp đầu tiên.

**Bẫy 2 — Bác sĩ ở hai đầu.** `BS101` (đầu lịch) và `BS112` (cuối lịch) phải đủ lượt; vị trí sau cuối của `BS112` là 8.

**Bẫy 3 — Bác sĩ chưa có lịch.** `BS105` (giữa), `BS100` (nhỏ hơn mọi mã), `BS120` (lớn hơn mọi mã): 0 lượt, vị trí chèn đúng; lịch rỗng cũng vậy.

**Bẫy 4 — Thêm đúng chỗ.** Lượt mới đứng đúng theo giờ trong nhóm của bác sĩ (sớm nhất, muộn nhất, ở giữa); trùng giờ hoặc dữ liệu sai thì không thêm.

**Bẫy 5 — Lịch toàn hệ thống.** 20.000 lần tra trên 200.000 lượt khám trong 2 giây; không dùng `bisect`, không duyệt cả lịch.

### 4. Yêu cầu

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy; luồng chương trình (mã giả hoặc các bước).
- Giải thuật `first_position` và `after_last` từng bước, chỉ ra đúng một chỗ khác nhau (`>=` và `>`); chạy tay hai hàm với `BS104` và `BS105` trên dữ liệu mẫu.
- Vì sao "gặp là dừng rồi đi ngược, đi xuôi" vừa chậm (bác sĩ có k lượt) vừa dễ sót; Big-O hai cách.
- Cách `add_visit` tìm chỗ chèn theo giờ trong đoạn của bác sĩ; Big-O của tra cứu và của thêm.

**(2) Triển khai code**

- Viết các hàm trong `lich_kham.py` (giữ tên, tham số; hàm "Có sẵn" giữ nguyên) và chương trình menu trong `main.py`. Hàm nghiệp vụ không gọi `input()`, `print()`.
- Thông báo đúng từng chữ như đề; không dừng vì lỗi ở bất kỳ thao tác nào; tên biến snake_case, có chú thích.
- `python kiem_tra.py` đạt cả 4 mục (mục cuối tự chạy `main.py`, gõ một loạt lựa chọn có cả dữ liệu sai, và kiểm tra các thông báo của đề).

### 5. Quy định nộp bài

1. Tạo kho GitHub riêng, đặt tên `[Tên Lớp]_IT301_Session20_TH02`. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-20-thuc-hanh-cli/bai-02 rồi chép các tệp vào kho: `lich_kham.py`, `main.py`, `kiem_tra.py`, `PHAN_TICH.md`.
2. Mức AI: AI-0 (tự làm, không dùng AI).
3. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
