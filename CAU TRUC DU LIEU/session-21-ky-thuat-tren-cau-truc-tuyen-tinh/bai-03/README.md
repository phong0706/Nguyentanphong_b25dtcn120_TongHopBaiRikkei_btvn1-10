# Lỗi cảnh báo mã đặt chỗ bị dán lặp khi nhập đoàn trên iVIVU

### 1. Bối cảnh nghiệp vụ

![Hai mã dán lặp viết khác kiểu chữ không bị phát hiện; cảnh báo còn in ngược số dòng.](minh_hoa.png)

*Hai mã dán lặp viết khác kiểu chữ không bị phát hiện; cảnh báo còn in ngược số dòng.*

Bạn là kỹ sư phần mềm trong nhóm đặt phòng đoàn của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Đại lý du lịch dán vào hệ thống danh sách **mã đặt chỗ** của cả đoàn (chép từ Excel, mỗi dòng một mã). Nếu một mã bị dán hai lần, khách sạn giữ hai phòng cho cùng một khách và đại lý bị tính phí phòng trống. Vì vậy trước khi lưu, màn hình "Nhập đoàn" gọi `find_duplicate(codes)` để cảnh báo mã bị lặp.

Mã chép từ Excel hay lẫn khoảng trắng và chữ thường: `" iv3310"` và `"IV3310"` là **một mã**. Hàm `normalize(code)` (có sẵn, đúng) bỏ khoảng trắng hai đầu và đổi sang chữ hoa.

Nhóm viết hàm theo cách **duyệt một lượt, ghi nhớ số đã gặp** của Lesson 03, đặc tả:

- Đầu vào: list mã theo thứ tự dán (có thể rỗng).
- Đầu ra: `(vị trí lần đầu, vị trí lần lặp lại)` của mã lặp lại **gặp sớm nhất khi duyệt**, vị trí lần đầu luôn nhỏ hơn; hoặc `None` nếu không có mã nào lặp.
- Giải thuật: B1 tạo từ điển rỗng `seen` (mã đã chuẩn hóa → vị trí); B2 lấy lần lượt từng mã, **chuẩn hóa**; B3 mã đã chuẩn hóa có trong `seen` thì trả `(seen[mã], vị trí đang xét)`; B4 chưa có thì ghi mã đã chuẩn hóa cùng vị trí vào `seen`; hết list thì trả `None`.

Hàm `report(codes)` tạo dòng cảnh báo, đếm dòng từ 1 như trên Excel.

Kịch bản kiểm tra (đoạn cuối tệp): bốn mã có `IV2051` lặp lại đúng kiểu chữ; năm mã có hai mã lặp lại nhưng viết khác kiểu; ba mã không lặp; danh sách rỗng.

Kết quả đúng cần hiển thị:

```plaintext
Dòng 3 trùng dòng 1: IV2051
Dòng 3 trùng dòng 2: IV3310
3 mã, không trùng
0 mã, không trùng
```

### 2. Vấn đề hiện tại

Đại lý và nhóm vận hành phản ánh:

- Danh sách năm mã có `" iv3310"` và `"iv2051 "` dán lặp vẫn được báo "5 mã, không trùng"; khách sạn giữ thừa hai phòng.
- Khi mã lặp lại đúng kiểu chữ, cảnh báo in ngược: "Dòng 1 trùng dòng 3", làm nhân viên xóa nhầm dòng gốc thay vì dòng dán thừa.
- Đợt kiểm thử trước chỉ kiểm tra hàm có trả về "một cặp vị trí" hay không, không kiểm tra thứ tự hai vị trí.

Nhắc lại kiến thức (Lesson 03):

- Từ điển trả lời "đã gặp chưa" trong thời gian trung bình O(1), nhưng chỉ đúng khi **khóa lúc tra và khóa lúc ghi cùng một dạng**.
- Giá trị ghi trong từ điển là vị trí lần đầu gặp; vị trí đang xét là lần lặp lại, luôn lớn hơn.
- Tra trước, ghi sau: lúc tra, từ điển chỉ chứa các phần tử đứng trước phần tử đang xét.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `ma_dat_cho.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def normalize(code):
    # Bỏ khoảng trắng hai đầu, đổi sang chữ hoa.
    return code.strip().upper()


def find_duplicate(codes):
    # Duyệt một lượt, nhớ các mã đã gặp trong từ điển seen.
    # Trả (vị trí lần đầu, vị trí lần lặp lại) hoặc None.
    seen = {}
    for j in range(len(codes)):
        if codes[j] in seen:
            return j, seen[codes[j]]
        seen[normalize(codes[j])] = j
    return None


def report(codes):
    # Dòng cảnh báo cho nhân viên nhập liệu.
    duplicate = find_duplicate(codes)
    if duplicate is None:
        return f"{len(codes)} mã, không trùng"
    first, again = duplicate
    return f"Dòng {again + 1} trùng dòng {first + 1}: {normalize(codes[again])}"


if __name__ == "__main__":
    print(report(["IV2051", "IV3310", "IV2051", "IV4102"]))
    print(report(["IV2051", "IV3310", " iv3310", "IV4102", "iv2051 "]))
    print(report(["IV2051", "IV3310", "IV4102"]))
    print(report([]))
```

Kết quả hiển thị trên Console:

```plaintext
Dòng 1 trùng dòng 3: IV2051
5 mã, không trùng
3 mã, không trùng
0 mã, không trùng
```

Đối chiếu với kết quả đúng: dòng thứ nhất in ngược hai số dòng; dòng thứ hai bỏ sót cả hai mã lặp viết khác kiểu. Hàm `normalize` đúng, nên lỗi nằm trong `find_duplicate`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại với danh sách năm mã: ghi từng vòng gồm `j`, `codes[j]`, khóa được tra, kết quả tra, nội dung `seen` sau vòng đó.
- Vì sao `" iv3310"` không được tìm thấy dù `seen` đã có `"IV3310"`? Dòng nào sai, trái với bước nào của giải thuật?
- Dòng nào làm hai vị trí bị đảo? Lỗi trái với phần nào của đặc tả đầu ra? Dòng cảnh báo bị ảnh hưởng thế nào?
- Chạy tay lại danh sách năm mã sau khi sửa: hàm dừng ở vòng nào, trả về gì?
- Với `["A", "B", "C", "B", "A"]`, vì sao kết quả là `(1, 3)` chứ không phải `(0, 4)`?
- Nếu dùng list thay cho từ điển để ghi nhớ mã đã gặp, 100.000 mã không lặp cần khoảng bao nhiêu phép so? Với từ điển thì sao?
- Độ phức tạp thời gian và bộ nhớ phụ của `find_duplicate` theo n mã.
- Ghi năm bộ dữ liệu thử: list rỗng; một mã; hai mã giống hệt; hai mã khác kiểu chữ; không lặp. Kèm kết quả mong đợi và kết quả chạy thật.

**(2) Sửa lỗi**

- Sửa `find_duplicate` trong `ma_dat_cho.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi cảnh báo; không sửa `normalize`; không dùng vòng lặp lồng nhau, `count()`, `index()`.
- Không sửa đoạn chạy thử.
- Chạy `python ma_dat_cho.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex03`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-03 rồi chép các tệp vào kho: `ma_dat_cho.py`, `test_ma_dat_cho.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `ma_dat_cho.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
