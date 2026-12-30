# Lỗi gợi ý hai dịch vụ dùng hết voucher trên iVIVU

### 1. Bối cảnh nghiệp vụ

![Khách có voucher 730 bị báo không có cặp nào; khách có voucher 300 lại được gợi ý một dịch vụ tính hai lần.](minh_hoa.png)

*Khách có voucher 730 bị báo không có cặp nào; khách có voucher 300 lại được gợi ý một dịch vụ tính hai lần.*

Bạn là kỹ sư phần mềm trong nhóm thanh toán của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Khi đặt phòng, khách được tặng một **voucher dịch vụ** (nghìn đồng). Voucher chỉ dùng được khi khách chọn **đúng hai dịch vụ khác nhau** có tổng giá **bằng đúng** giá trị voucher (voucher không trả lại tiền thừa, không cho bù thêm). Màn hình "Dùng voucher" gọi `find_combo(prices, voucher)` để gợi ý một cặp dịch vụ, với `prices` là list giá các dịch vụ kèm phòng của khách sạn (đưa đón sân bay, bữa tối, spa, tour nửa ngày...), theo đúng thứ tự hiển thị, chưa xếp.

Nhóm viết hàm theo lời giải **vét cạn** của Lesson 01, đặc tả:

- Đầu vào: list giá (có thể rỗng) và giá trị voucher.
- Đầu ra: `((i, j), số cặp đã xét)` với `i < j`, hoặc `(None, số cặp đã xét)`. Mỗi lần cộng hai giá là một cặp, **kể cả cặp tìm thấy**.
- Giải thuật: B1 lấy lần lượt từng dịch vụ làm dịch vụ thứ nhất; B2 với dịch vụ thứ nhất đó, lấy lần lượt từng dịch vụ **đứng sau** làm dịch vụ thứ hai; B3 tổng hai giá bằng voucher thì trả cặp vị trí; B4 **thử hết mọi cặp** mà chưa thấy thì báo không có.

Hàm `report(prices, voucher)` tạo dòng thông báo cho khách.

Kịch bản kiểm tra (đoạn cuối tệp): sáu dịch vụ giá `[150, 320, 480, 250, 600, 410]`; voucher 730 và 1080 (có cặp), 960 và 300 (không có cặp: chỉ có một dịch vụ 480 và một dịch vụ 150), 2000 (lớn hơn mọi tổng), và khách sạn chưa có dịch vụ nào.

Kết quả đúng cần hiển thị:

```plaintext
Voucher 730: dịch vụ 1 và 5 (320 + 410), xét 9 cặp
Voucher 1080: dịch vụ 2 và 4 (480 + 600), xét 11 cặp
Voucher 960: không có cặp nào, xét 15 cặp
Voucher 300: không có cặp nào, xét 15 cặp
Voucher 2000: không có cặp nào, xét 15 cặp
Voucher 500: không có cặp nào, xét 0 cặp
```

### 2. Vấn đề hiện tại

Bộ phận chăm sóc khách hàng phản ánh:

- Khách có voucher 730 được báo "không có cặp nào" dù bữa tối 320 và spa 410 cộng lại đúng 730; khách bỏ voucher.
- Khách có voucher 300 được gợi ý "dịch vụ 0 và 0": hệ thống tính dịch vụ đưa đón 150 hai lần, đến bước thanh toán thì bị từ chối.
- Số cặp đã xét trong nhật ký không bao giờ vượt quá 6, dù sáu dịch vụ có 15 cặp; với khách sạn chưa có dịch vụ nào, màn hình báo `TypeError`.

Nhắc lại kiến thức (Lesson 01):

- Vét cạn thử mọi cặp `(i, j)` với `i < j`: vòng trong bắt đầu từ `i + 1`, nên không ghép một phần tử với chính nó và không thử một cặp hai lần.
- Chỉ được kết luận "không có" sau khi **cả hai vòng lặp** kết thúc. Vị trí thụt lề của lệnh `return` quyết định nó thuộc vòng nào.
- n phần tử có nhiều nhất n(n - 1) / 2 cặp; kiểm thử phải có list rỗng, một phần tử, cặp đầu, cặp cuối và trường hợp không có cặp.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `ghep_dich_vu.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def find_combo(prices, voucher):
    # Vét cạn: trả ((i, j), số cặp đã xét) hoặc (None, số cặp đã xét).
    pairs = 0
    for i in range(len(prices)):
        for j in range(i, len(prices)):
            pairs += 1
            if prices[i] + prices[j] == voucher:
                return (i, j), pairs
        return None, pairs


def report(prices, voucher):
    # Dòng thông báo cho khách: cặp dịch vụ dùng hết voucher, hoặc không có cặp nào.
    combo, pairs = find_combo(prices, voucher)
    if combo is None:
        return f"Voucher {voucher}: không có cặp nào, xét {pairs} cặp"
    i, j = combo
    return f"Voucher {voucher}: dịch vụ {i} và {j} ({prices[i]} + {prices[j]}), xét {pairs} cặp"


if __name__ == "__main__":
    prices = [150, 320, 480, 250, 600, 410]
    for voucher in [730, 1080, 960, 300, 2000]:
        print(report(prices, voucher))
    print(report([], 500))
```

Kết quả hiển thị trên Console:

```plaintext
Voucher 730: không có cặp nào, xét 6 cặp
Voucher 1080: không có cặp nào, xét 6 cặp
Voucher 960: không có cặp nào, xét 6 cặp
Voucher 300: dịch vụ 0 và 0 (150 + 150), xét 1 cặp
Voucher 2000: không có cặp nào, xét 6 cặp
Traceback (most recent call last):
  ...
    combo, pairs = find_combo(prices, voucher)
TypeError: cannot unpack non-iterable NoneType object
```

Đối chiếu với kết quả đúng: voucher 730 và 1080 bị báo không có; voucher 300 được gợi ý một dịch vụ ghép với chính nó; số cặp đã xét không bao giờ vượt quá 6; list rỗng làm chương trình dừng vì hàm không trả về gì. Danh sách giá không đổi, nên lỗi nằm trong `find_combo`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại với voucher 730: ghi từng cặp `(i, j)` được xét, tổng hai giá, giá trị `pairs`; ghi rõ hàm kết thúc ở dòng nào và vì sao.
- Dòng nào làm hàm báo "không có" khi mới thử các cặp của dịch vụ đầu tiên? Lỗi trái với bước nào của giải thuật? Lệnh đó phải thụt lề ở mức nào?
- Dòng nào làm một dịch vụ bị ghép với chính nó? Lỗi trái với bước nào? Vì sao voucher 730 không lộ ra lỗi này?
- Chạy tay lại với voucher 960 sau khi sửa cả hai lỗi: hàm xét bao nhiêu cặp và trả về gì?
- Khách sạn có 40 dịch vụ: hàm xét nhiều nhất bao nhiêu cặp? Viết công thức theo n.
- Vì sao với list rỗng mã hiện tại gây `TypeError`? Sau khi sửa, `find_combo([], 500)`, `find_combo([480], 960)` và `find_combo([480, 480], 960)` trả về gì?
- Độ phức tạp thời gian và bộ nhớ phụ của `find_combo` theo n dịch vụ.
- Ghi năm bộ dữ liệu thử: list rỗng; một dịch vụ; cặp ở cuối list; voucher bằng hai lần một giá; không có cặp. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `find_combo` trong `ghep_dich_vu.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi thông báo; không dùng `dict`, `set`, `sort` (bài này luyện lời giải vét cạn làm bản đối chiếu).
- Không sửa đoạn chạy thử.
- Chạy `python ghep_dich_vu.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex01`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-01 rồi chép các tệp vào kho: `ghep_dich_vu.py`, `test_ghep_dich_vu.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `ghep_dich_vu.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
