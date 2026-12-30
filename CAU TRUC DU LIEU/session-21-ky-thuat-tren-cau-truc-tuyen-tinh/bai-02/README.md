# Lỗi ghép hai phòng vừa đúng ngân sách của đoàn trên iVIVU

### 1. Bối cảnh nghiệp vụ

![Màn hình ghép phòng gợi ý một phòng 520 tính hai lần cho ngân sách 1040; nhật ký ghi sai số bước.](minh_hoa.png)

*Màn hình ghép phòng gợi ý một phòng 520 tính hai lần cho ngân sách 1040; nhật ký ghi sai số bước.*

Bạn là kỹ sư phần mềm trong nhóm đặt phòng đoàn của iVIVU, nền tảng đặt phòng khách sạn và tour trực tuyến.

Một công ty đặt **hai phòng** cho hai nhân viên đi công tác và chỉ được duyệt một khoản cố định cho cả hai phòng (nghìn đồng mỗi đêm). Điều phối viên cần hai phòng **khác nhau** có tổng giá **bằng đúng** khoản đó. Khách sạn gửi list giá các phòng còn trống, **đã xếp tăng dần**, và màn hình "Ghép phòng" gọi `find_rooms(prices, budget)`.

Nhóm viết hàm theo kỹ thuật **hai con trỏ** của Lesson 02, đặc tả:

- Đầu vào: list giá đã xếp tăng dần (có thể rỗng) và ngân sách.
- Đầu ra: `((lo, hi), số bước)` với `lo < hi`, hoặc `(None, số bước)`. **Số bước** là số lần tính tổng hai giá, **kể cả lần tìm thấy**.
- Giải thuật: B1 đặt con trỏ đầu `lo` ở phòng rẻ nhất, con trỏ cuối `hi` ở phòng đắt nhất; B2 hai con trỏ **đã gặp nhau** thì báo không có; B3 tính tổng hai giá, tăng số bước; bằng ngân sách thì trả cặp vị trí; B4 tổng nhỏ hơn thì dịch `lo` sang phải, ngược lại dịch `hi` sang trái, quay lại B2.

Hàm `report(prices, budget)` tạo dòng thông báo cho điều phối viên.

Kịch bản kiểm tra (đoạn cuối tệp): bảy phòng giá `[450, 520, 610, 700, 780, 890, 950]`; ngân sách 1310 và 1400 (có cặp), 1040 (không có cặp: chỉ có một phòng 520), 2000 (lớn hơn mọi tổng), 800 (nhỏ hơn mọi tổng); khách sạn chỉ còn một phòng 700 với ngân sách 1400; và khách sạn hết phòng.

Kết quả đúng cần hiển thị:

```plaintext
Ngân sách 1310: phòng 2 và 3 (610 + 700), 6 bước
Ngân sách 1400: phòng 0 và 6 (450 + 950), 1 bước
Ngân sách 1040: không có hai phòng nào, 6 bước
Ngân sách 2000: không có hai phòng nào, 6 bước
Ngân sách 800: không có hai phòng nào, 6 bước
Ngân sách 1400: không có hai phòng nào, 0 bước
Ngân sách 1400: không có hai phòng nào, 0 bước
```

### 2. Vấn đề hiện tại

Điều phối viên và nhóm vận hành phản ánh:

- Với ngân sách 1040, màn hình gợi ý "phòng 1 và 1": một phòng 520 bị tính hai lần. Khách sạn chỉ còn một phòng 700 mà ngân sách 1400 vẫn được báo là ghép được "phòng 0 và 0".
- Nhật ký ghi ngân sách 1400 tìm thấy sau 0 bước, ngân sách 1310 sau 5 bước, ít hơn số lần hàm thật sự tính tổng.
- Khi không có cặp nào, nhật ký ghi 7 bước cho list bảy phòng, trong khi hai con trỏ chỉ có thể dịch nhiều nhất 6 lần.

Nhắc lại kiến thức (Lesson 02):

- Vòng lặp chạy khi `lo < hi`. Khi `lo == hi`, hai con trỏ chỉ cùng một phần tử: không còn cặp nào, và tính tổng lúc đó là ghép phần tử với chính nó.
- Mỗi lần tính tổng là một bước; lệnh đếm phải đứng **trước** lệnh `return` trong vòng lặp.
- Mỗi bước loại đúng một phần tử, nên list n phần tử cần nhiều nhất n - 1 bước.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `ghep_phong.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def find_rooms(prices, budget):
    # Hai con trỏ trên prices đã xếp tăng dần.
    # Trả ((lo, hi), số bước) hoặc (None, số bước).
    lo = 0
    hi = len(prices) - 1
    steps = 0
    while lo <= hi:
        total = prices[lo] + prices[hi]
        if total == budget:
            return (lo, hi), steps
        steps += 1
        if total < budget:
            lo += 1
        else:
            hi -= 1
    return None, steps


def report(prices, budget):
    # Dòng thông báo cho điều phối viên đoàn.
    rooms, steps = find_rooms(prices, budget)
    if rooms is None:
        return f"Ngân sách {budget}: không có hai phòng nào, {steps} bước"
    lo, hi = rooms
    return f"Ngân sách {budget}: phòng {lo} và {hi} ({prices[lo]} + {prices[hi]}), {steps} bước"


if __name__ == "__main__":
    prices = [450, 520, 610, 700, 780, 890, 950]
    for budget in [1310, 1400, 1040, 2000, 800]:
        print(report(prices, budget))
    print(report([700], 1400))
    print(report([], 1400))
```

Kết quả hiển thị trên Console:

```plaintext
Ngân sách 1310: phòng 2 và 3 (610 + 700), 5 bước
Ngân sách 1400: phòng 0 và 6 (450 + 950), 0 bước
Ngân sách 1040: phòng 1 và 1 (520 + 520), 6 bước
Ngân sách 2000: không có hai phòng nào, 7 bước
Ngân sách 800: không có hai phòng nào, 7 bước
Ngân sách 1400: phòng 0 và 0 (700 + 700), 0 bước
Ngân sách 1400: không có hai phòng nào, 0 bước
```

Đối chiếu với kết quả đúng: hai dòng tìm thấy thiếu một bước; ngân sách 1040 và trường hợp một phòng bị ghép một phòng với chính nó; hai dòng không có cặp ghi 7 bước thay vì 6. List giá không đổi và đã xếp tăng dần, nên lỗi nằm trong `find_rooms`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại với ngân sách 1040: ghi từng vòng gồm `lo`, `hi`, tổng, `steps` và quyết định; ghi rõ vòng nào đáng lẽ không được chạy.
- Dòng nào làm một phòng bị ghép với chính nó? Lỗi trái với bước nào của giải thuật? Vì sao ngân sách 1310 không lộ ra lỗi này?
- Dòng nào làm số bước bị thiếu ở lần tìm thấy? Lỗi trái với bước nào?
- Vì sao cùng một lỗi lại làm trường hợp không có cặp ghi **thừa** một bước (7 thay vì 6)?
- Chạy tay lại với ngân sách 1310 sau khi sửa: ghi bảng sáu bước và kết quả.
- Với list 5.000 phòng, số bước nhiều nhất là bao nhiêu? Hàm vét cạn xét nhiều nhất bao nhiêu cặp?
- Độ phức tạp thời gian và bộ nhớ phụ của `find_rooms`; hàm còn đúng không nếu list giá chưa xếp? Nêu một ví dụ ba phòng.
- Ghi năm bộ dữ liệu thử: list rỗng; một phòng; hai phòng cùng giá; ngân sách bằng hai lần một giá; ngân sách nhỏ hơn mọi tổng. Kèm kết quả mong đợi và kết quả chạy thật.

**(2) Sửa lỗi**

- Sửa `find_rooms` trong `ghep_phong.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi thông báo; không dùng vòng lặp lồng nhau, `dict`, `set`.
- Không sửa đoạn chạy thử.
- Chạy `python ghep_phong.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session21_Ex02`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-21-ky-thuat-tren-cau-truc-tuyen-tinh/bai-02 rồi chép các tệp vào kho: `ghep_phong.py`, `test_ghep_phong.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `ghep_phong.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
