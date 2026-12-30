# Lỗi máy quét báo "không có" với kiện đầu và cuối list giao hàng của GHN

### 1. Bối cảnh nghiệp vụ

![Nhân viên quét kiện đầu và kiện cuối list giao hôm nay thì máy báo không có; nhật ký ghi thiếu số bước.](minh_hoa.png)

*Nhân viên quét kiện đầu và kiện cuối list giao hôm nay thì máy báo không có; nhật ký ghi thiếu số bước.*

Bạn là kỹ sư phần mềm trong nhóm ứng dụng bưu cục của Giao Hàng Nhanh (GHN), công ty chuyển phát với hàng trăm bưu cục trên cả nước.

Mỗi sáng, bưu cục Thủ Đức nhận list **mã vận đơn** cần giao trong ngày, **đã xếp tăng dần**. Mã có dạng `"GH"` cộng năm chữ số, cùng độ dài nên so sánh chuỗi cho đúng thứ tự số. Khi nhân viên quét một kiện hàng, máy quét gọi `find_order(codes, code)` để biết kiện có trong list giao hôm nay không; mỗi lần tra được ghi một dòng nhật ký để đối soát khi khách khiếu nại.

Nhóm viết hàm theo tìm kiếm nhị phân của Lesson 02, đặc tả:

- Đầu vào: list mã đã xếp tăng dần (có thể rỗng) và mã cần tìm.
- Đầu ra: `(vị trí, số bước)` nếu có, `(None, số bước)` nếu không có. **Số bước** là số lần xét `codes[mid]`, **kể cả lần tìm thấy**.
- Giải thuật: B1 `lo = 0`, `hi = len(codes) - 1`, `steps = 0`; B2 `lo > hi` thì trả `(None, steps)`; B3 tính `mid`, tăng `steps`, `codes[mid] == code` thì trả `(mid, steps)`; B4 `codes[mid] < code` thì `lo = mid + 1`, ngược lại `hi = mid - 1`, quay lại B2.

Hàm `report(codes, code)` in dòng nhật ký: `"<mã>: vị trí <i>, <s> bước"` hoặc `"<mã>: không có, <s> bước"`.

Kịch bản kiểm tra (đoạn cuối tệp): list 8 mã của một tuyến giao; tra mã ở giữa `GH10088`, mã đầu `GH10021`, mã cuối `GH10230`, mã không có `GH10100`, và tra trên list rỗng (ngày bưu cục nghỉ).

Kết quả đúng cần hiển thị:

```plaintext
GH10088: vị trí 3, 1 bước
GH10021: vị trí 0, 3 bước
GH10230: vị trí 7, 4 bước
GH10100: không có, 3 bước
GH10021: không có, 0 bước
```

### 2. Vấn đề hiện tại

Nhân viên bưu cục và nhóm đối soát phản ánh:

- Quét kiện `GH10021` (kiện đầu list) và `GH10230` (kiện cuối list), máy báo "không có" dù hai kiện có trong list giao hôm nay; kiện bị để lại kho.
- Nhật ký ghi số bước ít hơn số lần máy thật sự xét: kiện `GH10088` tìm thấy ngay lần xét đầu tiên mà nhật ký ghi 0 bước.
- Đợt kiểm thử trước chỉ quét kiện `GH10088` nằm giữa list, vị trí đúng, nên lỗi lọt ra bản phát hành.

Nhắc lại kiến thức (Lesson 02, Lesson 03):

- Đoạn đang xét còn phần tử khi `lo <= hi`; khi `lo == hi` đoạn vẫn còn **một** phần tử cần xét.
- Mỗi lần xét `codes[mid]` là một bước; lệnh đếm phải nằm **trước** mọi lệnh `return` trong vòng lặp.
- Kiểm thử ở biên: phần tử đầu, phần tử cuối, list rỗng, list một phần tử, mã không có.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `tra_van_don.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def find_order(codes, code):
    # Tìm code trong list mã vận đơn đã xếp tăng dần.
    # Trả (vị trí hoặc None, số lần xét codes[mid]).
    lo = 0
    hi = len(codes) - 1
    steps = 0
    while lo < hi:
        mid = (lo + hi) // 2
        if codes[mid] == code:
            return mid, steps
        steps += 1
        if codes[mid] < code:
            lo = mid + 1
        else:
            hi = mid - 1
    return None, steps


def report(codes, code):
    # Dòng nhật ký tra cứu: "<mã>: vị trí <i>, <s> bước" hoặc "<mã>: không có, <s> bước".
    index, steps = find_order(codes, code)
    if index is None:
        return f"{code}: không có, {steps} bước"
    return f"{code}: vị trí {index}, {steps} bước"


if __name__ == "__main__":
    codes = ["GH10021", "GH10047", "GH10052", "GH10088", "GH10113", "GH10160", "GH10194", "GH10230"]
    for code in ["GH10088", "GH10021", "GH10230", "GH10100"]:
        print(report(codes, code))
    print(report([], "GH10021"))
```

Kết quả hiển thị trên Console:

```plaintext
GH10088: vị trí 3, 0 bước
GH10021: không có, 2 bước
GH10230: không có, 3 bước
GH10100: không có, 2 bước
GH10021: không có, 0 bước
```

Đối chiếu với kết quả đúng: mã giữa vẫn tìm được nhưng ghi 0 bước thay vì 1; mã đầu và mã cuối bị báo không có; số bước của bốn dòng tra trên list 8 mã đều thiếu. Dữ liệu vào không đổi và đã xếp tăng dần, nên lỗi nằm trong `find_order`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại khi tra `GH10021`: ghi từng vòng gồm `lo`, `hi`, `mid`, `codes[mid]`, `steps` và quyết định; ghi lý do vòng lặp dừng.
- Dòng nào làm mã đầu và mã cuối bị báo không có? Lỗi trái với bước nào của giải thuật? Vì sao mã giữa `GH10088` không bị ảnh hưởng?
- Dòng nào làm số bước bị thiếu? Vì sao vòng tìm thấy không được đếm? Lỗi trái với bước nào?
- Chạy tay lại khi tra `GH10230` sau khi sửa cả hai lỗi: ghi bảng các vòng và kết quả.
- Với list 1.000 mã, số bước nhiều nhất là bao nhiêu? Vì sao? Mã nào chỉ cần 1 bước?
- Vì sao `report([], "GH10021")` phải in 0 bước? Hàm sau khi sửa có truy cập `codes[mid]` nào không?
- Độ phức tạp thời gian và bộ nhớ phụ của `find_order` theo n mã.
- Ghi năm bộ dữ liệu thử: list rỗng; list một mã (có và không có); mã đầu; mã cuối; mã không có. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `find_order` trong `tra_van_don.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi nhật ký; không dùng `in`, `index()`, module `bisect`.
- Không sửa đoạn chạy thử.
- Chạy `python tra_van_don.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex01`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-01 rồi chép các tệp vào kho: `tra_van_don.py`, `test_tra_van_don.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `tra_van_don.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
