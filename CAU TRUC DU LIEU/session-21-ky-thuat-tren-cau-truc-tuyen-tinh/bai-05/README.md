# Lỗi đối soát hai khoản đặt cọc gộp trong một lần chuyển khoản trên iVIVU

### 1. Bối cảnh nghiệp vụ

![Khoản chuyển 1800 bị báo khớp với một đơn 900 tính hai lần; cuối tháng đối soát chạy mãi không xong.](minh_hoa.png)

*Khoản chuyển 1800 bị báo khớp với một đơn 900 tính hai lần; cuối tháng đối soát chạy mãi không xong.*

Bạn là kỹ sư phần mềm trong nhóm kế toán của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Đại lý du lịch thường **gộp tiền đặt cọc của hai đơn** vào một lần chuyển khoản mà không ghi mã đơn. Kế toán có sổ đặt cọc trong ngày: `amounts[k]` là số tiền (nghìn đồng) của đơn thứ k, theo **thứ tự ghi sổ**, chưa xếp, và kế toán cần **đúng vị trí trong sổ** để đánh dấu đã thu. Màn hình "Đối soát" gọi `find_two_deposits(amounts, transfer)` để tìm hai đơn khác nhau có tổng tiền đặt cọc bằng đúng khoản chuyển.

Xếp lại sổ để dùng hai con trỏ sẽ làm mất vị trí gốc, nên nhóm chọn cách **duyệt một lượt với bảng băm** của Lesson 03, đặc tả:

- Đầu vào: list số tiền (có thể rỗng, có thể có hai đơn cùng số tiền) và khoản chuyển.
- Đầu ra: `((i, j), số khoản đã xét)` với `i < j`, hoặc `(None, số khoản đã xét)`.
- Giải thuật: B1 tạo từ điển rỗng `seen` (số tiền → vị trí); B2 lấy lần lượt từng khoản, tăng số khoản đã xét; B3 tính số còn thiếu `need = transfer - amounts[j]`; B4 `need` có trong `seen` thì trả `(seen[need], j)`; B5 chưa có thì ghi khoản đang xét vào `seen`; hết sổ thì trả `None`.
- Sổ cuối tháng có hàng chục nghìn đơn, mỗi lần đối soát phải xong trong 2 giây.

Hàm `report(amounts, transfer)` tạo dòng đối soát.

Kịch bản kiểm tra (đoạn cuối tệp): sổ sáu đơn `[900, 350, 1250, 600, 350, 800]`; khoản chuyển 1500 và 1600 (có cặp), 700 (hai đơn cùng đặt cọc 350), 1800 (không khớp: chỉ có một đơn 900); và sổ rỗng.

Kết quả đúng cần hiển thị:

```plaintext
Chuyển khoản 1500: đơn 0 và 3 (900 + 600), xét 4 khoản
Chuyển khoản 1600: đơn 1 và 2 (350 + 1250), xét 3 khoản
Chuyển khoản 700: đơn 1 và 4 (350 + 350), xét 5 khoản
Chuyển khoản 1800: không khớp hai đơn nào, xét 6 khoản
Chuyển khoản 1500: không khớp hai đơn nào, xét 0 khoản
```

### 2. Vấn đề hiện tại

Kế toán và nhóm vận hành phản ánh:

- Khoản chuyển 1800 được báo khớp "đơn 0 và 0": đơn 900 bị tính hai lần, kế toán đánh dấu thu đủ trong khi đại lý còn thiếu 900.
- Khoản chuyển 700 được báo khớp "đơn 1 và 1" sau 2 khoản, trong khi hai đơn đặt cọc 350 nằm ở vị trí 1 và 4.
- Cuối tháng, đối soát trên sổ 60.000 đơn chạy rất lâu rồi bị hệ thống ngắt, dù hàm chỉ có một vòng lặp.
- Khoản 1500 và 1600 vẫn ra đúng, nên lỗi không bị phát hiện khi kiểm thử.

Nhắc lại kiến thức (Lesson 03):

- Tra trước, ghi sau: lúc tra, cấu trúc ghi nhớ chỉ được chứa các phần tử **đứng trước** phần tử đang xét, nếu không một phần tử sẽ ghép với chính nó.
- `need in seen` với `seen` là list phải dò từng phần tử: n lần tra tốn tới 0 + 1 + ... + (n - 1) phép so, tức O(n²), bằng vét cạn. Với từ điển, mỗi lần tra trung bình O(1).
- Hàm "trông như" duyệt một lượt chưa chắc là O(n): phải xét chi phí của từng thao tác bên trong vòng lặp.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `doi_soat_dat_coc.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def find_two_deposits(amounts, transfer):
    # Duyệt một lượt, nhớ các khoản đã gặp.
    # Trả ((i, j), số khoản đã xét) hoặc (None, số khoản đã xét).
    seen = []
    steps = 0
    for j in range(len(amounts)):
        steps += 1
        seen.append(amounts[j])
        need = transfer - amounts[j]
        if need in seen:
            return (seen.index(need), j), steps
    return None, steps


def report(amounts, transfer):
    # Dòng đối soát cho kế toán.
    orders, steps = find_two_deposits(amounts, transfer)
    if orders is None:
        return f"Chuyển khoản {transfer}: không khớp hai đơn nào, xét {steps} khoản"
    i, j = orders
    return f"Chuyển khoản {transfer}: đơn {i} và {j} ({amounts[i]} + {amounts[j]}), xét {steps} khoản"


if __name__ == "__main__":
    amounts = [900, 350, 1250, 600, 350, 800]
    for transfer in [1500, 1600, 700, 1800]:
        print(report(amounts, transfer))
    print(report([], 1500))
```

Kết quả hiển thị trên Console:

```plaintext
Chuyển khoản 1500: đơn 0 và 3 (900 + 600), xét 4 khoản
Chuyển khoản 1600: đơn 1 và 2 (350 + 1250), xét 3 khoản
Chuyển khoản 700: đơn 1 và 1 (350 + 350), xét 2 khoản
Chuyển khoản 1800: đơn 0 và 0 (900 + 900), xét 1 khoản
Chuyển khoản 1500: không khớp hai đơn nào, xét 0 khoản
```

Đối chiếu với kết quả đúng: khoản 700 và 1800 bị ghép một đơn với chính nó; hai khoản đầu đúng. Ngoài ra, test dữ liệu lớn trong `test_doi_soat_dat_coc.py` không qua vì quá thời gian. Sổ đặt cọc không đổi, nên cả hai lỗi nằm trong `find_two_deposits`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại với khoản chuyển 700: ghi từng vòng gồm `j`, `amounts[j]`, nội dung `seen` **lúc tra**, `need`, kết quả tra.
- Dòng nào làm một đơn bị ghép với chính nó? Lỗi trái với bước nào của giải thuật? Vì sao khoản 1500 và 1600 không lộ ra lỗi này?
- Với sổ 60.000 đơn không có cặp nào khớp, mã hiện tại thực hiện khoảng bao nhiêu phép so trong các lần `need in seen`? Vì sao hàm chỉ có một vòng `for` mà vẫn là O(n²)?
- Sau khi đổi sang từ điển, vì sao phải ghi `seen[amounts[j]] = j` (số tiền → vị trí) chứ không chỉ ghi số tiền?
- Chạy tay lại khoản 700 sau khi sửa cả hai lỗi: hàm dừng ở `j` nào, trả về gì?
- Sổ có hai đơn cùng 350 ở vị trí 1 và 4. Khi `j = 4`, `seen[350]` đang là bao nhiêu? Nếu sổ có ba đơn 350 thì hàm trả cặp nào?
- Độ phức tạp thời gian và bộ nhớ phụ của hàm sau khi sửa; so với hai con trỏ, vì sao ở đây không xếp sổ rồi dùng hai con trỏ?
- Ghi năm bộ dữ liệu thử: sổ rỗng; một đơn; hai đơn cùng số tiền; khoản chuyển bằng hai lần một đơn duy nhất; không có cặp. Kèm kết quả mong đợi và kết quả chạy thật.

**(2) Sửa lỗi**

- Sửa `find_two_deposits` trong `doi_soat_dat_coc.py` đúng đặc tả: kết quả đúng và đủ nhanh. Không đổi tên hàm, tham số, chuỗi thông báo; không xếp lại `amounts`; không dùng vòng lặp lồng nhau.
- Không sửa đoạn chạy thử.
- Chạy `python doi_soat_dat_coc.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex05`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-05 rồi chép các tệp vào kho: `doi_soat_dat_coc.py`, `test_doi_soat_dat_coc.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `doi_soat_dat_coc.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
