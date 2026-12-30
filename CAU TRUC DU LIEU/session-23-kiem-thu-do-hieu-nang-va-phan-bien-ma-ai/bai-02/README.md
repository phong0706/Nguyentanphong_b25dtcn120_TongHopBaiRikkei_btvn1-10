# Lỗi công cụ kiểm tra hàm phải báo lỗi của KiotViet

### 1. Bối cảnh nghiệp vụ

![Test chờ ValueError vẫn "đạt" khi hàm dừng vì TypeError, và cả khi hàm không báo lỗi nào.](minh_hoa.png)

*Test chờ ValueError vẫn "đạt" khi hàm dừng vì TypeError, và cả khi hàm không báo lỗi nào.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của KiotViet, phần mềm quản lý bán hàng cho cửa hàng bán lẻ.

Chức năng "Đổi giá bán" gọi `set_price(prices, code, price)`. Theo đặc tả, hàm phải **báo lỗi** trong hai trường hợp: giá không lớn hơn 0 thì báo `ValueError("giá phải lớn hơn 0")`, mã hàng chưa có thì báo `KeyError`. Thu ngân gõ sai mà phần mềm lặng lẽ ghi giá 0 là sự cố mất tiền, nên các trường hợp này phải có test.

Ứng dụng quản trị không chạy được pytest, nên nhóm viết `expect_error(func, args, error_type, text="")`, làm đúng việc của `pytest.raises(error_type, match=text)` (Lesson 01). Đặc tả:

- Gọi `func(*args)`.
- Hàm báo **đúng loại lỗi** `error_type` và lời báo lỗi **chứa** `text`: trả `"đạt"`.
- Đúng loại lỗi nhưng lời báo không chứa `text`: trả `không đạt: lời báo lỗi '...' không chứa '...'`.
- Báo **loại lỗi khác**: trả `không đạt: báo <loại lỗi thật>, chờ <loại lỗi đã hẹn>`.
- **Không báo lỗi**: trả `không đạt: không báo lỗi, chờ <loại lỗi đã hẹn>`.

Kịch bản kiểm tra (đoạn cuối tệp) gồm năm lời gọi `set_price`: giá 0; mã chưa có; giá gõ nhầm thành chữ `"ba mươi"` (Python báo `TypeError` khi so sánh chuỗi với số); giá 45 hợp lệ nhưng test lại chờ lỗi; giá -5 với lời báo lỗi chờ sai.

Kết quả đúng cần hiển thị:

```plaintext
đạt
đạt
không đạt: báo TypeError, chờ ValueError
không đạt: không báo lỗi, chờ ValueError
không đạt: lời báo lỗi 'giá phải lớn hơn 0' không chứa 'phải là số'
```

### 2. Vấn đề hiện tại

Nhóm kiểm thử phản ánh về `expect_error`:

- Test "giá là chữ phải báo `ValueError`" được ghi "đạt", trong khi `set_price` thật ra dừng vì `TypeError` ở phép so sánh: chỗ thiếu kiểm tra kiểu dữ liệu không ai nhìn thấy.
- Test chờ lỗi cho giá 45 cũng "đạt", dù `set_price` không báo lỗi nào và đã đổi giá.
- Một lập trình viên gõ nhầm tên hàm cần gọi; test của anh vẫn "đạt" suốt ba tuần.

Nhắc lại kiến thức (Lesson 01):

- `pytest.raises(Loại lỗi)` chỉ đạt khi khối lệnh báo **đúng loại lỗi đó**. Mọi lỗi đều là `Exception`, nên bắt `Exception` thì lỗi gõ nhầm cũng làm test đạt.
- Khối lệnh chạy xong mà không báo lỗi thì test **không đạt** (`DID NOT RAISE`).
- `match` kiểm tra thêm lời báo lỗi.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `kiem_tra_bao_loi.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def set_price(prices, code, price):
    # Có sẵn. Đổi giá bán của mã hàng code trong từ điển prices; giá phải lớn hơn 0 và mã phải đã có.
    if price <= 0:
        raise ValueError("giá phải lớn hơn 0")
    if code not in prices:
        raise KeyError(code)
    prices[code] = price


def expect_error(func, args, error_type, text=""):
    # Trả "đạt" nếu func(*args) báo đúng error_type và lời báo lỗi chứa text; ngược lại trả lý do không đạt.
    try:
        func(*args)
    except Exception as error:
        if text not in str(error):
            return f"không đạt: lời báo lỗi {str(error)!r} không chứa {text!r}"
    return "đạt"


if __name__ == "__main__":
    prices = {"SP01": 30, "SP02": 55}
    print(expect_error(set_price, (prices, "SP01", 0), ValueError, "lớn hơn 0"))
    print(expect_error(set_price, (prices, "SP99", 50), KeyError))
    print(expect_error(set_price, (prices, "SP01", "ba mươi"), ValueError))
    print(expect_error(set_price, (prices, "SP01", 45), ValueError))
    print(expect_error(set_price, (prices, "SP01", -5), ValueError, "phải là số"))
```

Kết quả hiển thị trên Console:

```plaintext
đạt
đạt
đạt
đạt
không đạt: lời báo lỗi 'giá phải lớn hơn 0' không chứa 'phải là số'
```

Đối chiếu với kết quả đúng: dòng 3 và dòng 4 phải là "không đạt" nhưng mã hiện tại ghi "đạt". Hàm `set_price` là dữ liệu thử, lỗi cần sửa nằm trong `expect_error`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại với lời gọi thứ ba (giá `"ba mươi"`): `set_price` báo lỗi gì, ở phép toán nào? Nhánh `except` nào bắt lỗi đó và hàm trả về gì?
- Dòng nào làm mọi loại lỗi đều được coi là đúng? Vì sao bắt `Exception` là quá rộng? Viết lại mệnh đề `except` cho đúng đặc tả.
- Chạy tay mã hiện tại với lời gọi thứ tư (giá 45): chương trình đi qua những dòng nào và vì sao trả "đạt"? Lệnh `return` nào đặt sai chỗ?
- Sau khi sửa, hàm cần mấy lối ra? Liệt kê từng lối ra kèm điều kiện và chuỗi trả về.
- Sau lời gọi thứ tư, giá của `SP01` trong `prices` là bao nhiêu? Vì sao test chờ lỗi cần chạy trên dữ liệu riêng?
- `expect_error([].pop, (), LookupError)` nên trả gì, biết `IndexError` là lớp con của `LookupError`? `pytest.raises` xử lý trường hợp này thế nào?
- Ghi năm bộ thử cho `expect_error`: đúng loại lỗi; đúng loại, sai lời báo; loại lỗi khác; không báo lỗi; gõ nhầm tên phương thức. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `expect_error` trong `kiem_tra_bao_loi.py` đúng đặc tả. Không đổi tên hàm, tham số, chuỗi thông báo.
- Không sửa `set_price` và đoạn chạy thử.
- Chạy `python kiem_tra_bao_loi.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 6 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session23_Ex02`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-23-kiem-thu-do-hieu-nang-va-phan-bien-ma-ai/bai-02 rồi chép các tệp vào kho: `kiem_tra_bao_loi.py`, `test_kiem_tra_bao_loi.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `kiem_tra_bao_loi.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
