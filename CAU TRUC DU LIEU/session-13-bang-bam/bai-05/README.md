# Lỗi đếm chuyến tính thưởng tài xế Xanh SM

### 1. Bối cảnh nghiệp vụ

![Tài xế nhận sai thưởng vì số chuyến bị đếm lệch, và tác vụ đếm cuối ngày chạy quá giờ chốt sổ.](minh_hoa.png)

*Tài xế nhận sai thưởng vì số chuyến bị đếm lệch, và tác vụ đếm cuối ngày chạy quá giờ chốt sổ.*

Bạn là kỹ sư phần mềm trong nhóm chính sách tài xế của Xanh SM.

Cuối mỗi ngày, hệ thống xuất **nhật ký chuyến**: một list mã tài xế, mỗi chuyến hoàn thành ghi một dòng. Từ nhật ký này, nhóm tính số chuyến của từng tài xế để trả **thưởng theo số chuyến** (ví dụ từ 2 chuyến trở lên trong khung giờ cao điểm). Ở Hà Nội, nhật ký một ngày có hàng trăm nghìn dòng và vài chục nghìn tài xế.

Đặc tả:

- `normalize(code)` (có sẵn): bỏ khoảng trắng hai đầu và đổi sang chữ in hoa. Ứng dụng tài xế bản cũ ghi mã kiểu `tx1001 ` nên mọi mã phải được chuẩn hóa **trước khi đếm**.
- `count_trips(log)`: trả dict `mã đã chuẩn hóa -> số chuyến`. Thứ tự khóa là thứ tự tài xế xuất hiện lần đầu trong nhật ký (dict của Python giữ thứ tự thêm khóa).
- `drivers_reaching(counts, target)`: list tài xế có **ít nhất** `target` chuyến, theo thứ tự trong `counts`.
- Nhật ký 200.000 dòng của 40.000 tài xế phải đếm xong trong vài phần mười giây.

Kịch bản kiểm tra (đoạn cuối tệp): đếm nhật ký 8 dòng có mã viết thường, có khoảng trắng; in số chuyến và danh sách đạt thưởng từ 2 chuyến; sau đó đếm nhật ký 200.000 dòng.

Kết quả của hàm này được chuyển thẳng sang bộ phận tài chính để chi thưởng, nên chỉ cần lệch một chuyến là tài xế nhận sai tiền: đếm thừa thì công ty chi sai, đếm thiếu thì tài xế khiếu nại.

Kết quả đúng cần hiển thị:

```plaintext
Số chuyến: {'TX1001': 4, 'TX1002': 2, 'TX1003': 1, 'TX1004': 1}
Đạt thưởng (từ 2 chuyến): ['TX1001', 'TX1002']
Nhật ký lớn: 200000 dòng, 40000 tài xế, TX00007 chạy 5 chuyến
```

### 2. Vấn đề hiện tại

Nhóm tài chính và tài xế phản ánh:

- Tài xế chạy 1 chuyến được ghi là 2 chuyến và nhận thưởng dù chưa đạt.
- Tài xế dùng ứng dụng bản cũ bị tách thành hai "tài xế" (`TX1001` và `tx1001 `), mỗi bên một phần số chuyến, nên không đạt thưởng.
- Tác vụ đếm cuối ngày ở Hà Nội chạy hơn một giờ và có hôm không xong trước giờ chốt sổ.

Nhắc lại kiến thức (Lesson 04 và Lesson 01):

- Mẫu đếm tần suất: `counts[key] = counts.get(key, 0) + 1`. Tham số thứ hai của `get` là giá trị khi khóa **chưa có**.
- `key in counts` trên dict là tra cứu bảng băm, trung bình O(1). `list(counts)` tạo một list mới chứa mọi khóa, tốn O(k) với k khóa, và `in` trên list đó lại là O(k).
- Muốn hai cách viết của cùng một mã được coi là một khóa thì phải đưa chúng về **cùng một chuỗi** trước khi dùng làm khóa.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `dem_chuyen.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def normalize(code):
    """Có sẵn. Mã tài xế chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def count_trips(log):
    # Trả dict mã tài xế (đã chuẩn hóa) -> số chuyến, theo thứ tự tài xế xuất hiện lần đầu.
    counts = {}
    for code in log:
        if code in list(counts):
            counts[code] = counts[code] + 1
        else:
            counts[code] = counts.get(code, 1) + 1
    return counts


def drivers_reaching(counts, target):
    # Danh sách tài xế có ít nhất target chuyến, theo thứ tự trong counts.
    return [code for code in counts if counts[code] >= target]


log = ["TX1001", "TX1002", "tx1001 ", "TX1003", "TX1001", " TX1002", "TX1004", "TX1001"]
counts = count_trips(log)
print("Số chuyến:", counts)
print("Đạt thưởng (từ 2 chuyến):", drivers_reaching(counts, 2))
big_log = ["TX%05d" % (i % 40000) for i in range(200000)]
big = count_trips(big_log)
print("Nhật ký lớn:", len(big_log), "dòng,", len(big), "tài xế, TX00007 chạy", big["TX00007"], "chuyến")
```

Kết quả hiển thị trên Console:

```plaintext
Số chuyến: {'TX1001': 4, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2, ' TX1002': 2, 'TX1004': 2}
Đạt thưởng (từ 2 chuyến): ['TX1001', 'TX1002', 'tx1001 ', 'TX1003', ' TX1002', 'TX1004']
(chương trình đứng yên, không in thêm gì; phải bấm Ctrl + C để dừng)
```

Đối chiếu với kết quả đúng: tài xế chạy 1 chuyến được đếm 2, `tx1001 ` và ` TX1002` thành khóa riêng, và tài xế ít chuyến cũng "đạt thưởng". Dòng cuối không hiện sau vài giây: chương trình chưa treo mà vẫn đang đếm, chỉ là rất chậm (thời gian phụ thuộc máy).

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `count_trips` của mã hiện tại trên 8 dòng nhật ký: ghi `counts` sau mỗi dòng.
- Vì sao lần đầu gặp một tài xế lại ghi 2? Dòng nào gây lỗi và phải sửa thế nào?
- `if code in list(counts)` tốn bao nhiêu bước khi dict đang có k khóa? Với nhật ký n dòng và k tài xế, cả hàm tốn bao nhiêu (Big-O)? Viết lại điều kiện để mỗi lần kiểm tra là O(1) trung bình. Có cần cả câu `if` không?
- Đo thời gian `count_trips` của mã hiện tại với nhật ký 10.000, 20.000, 40.000 dòng (k = n / 5 tài xế). Khi n gấp đôi, thời gian tăng khoảng mấy lần? Đo lại sau khi sửa.
- Mã phải được chuẩn hóa ở đâu: trước khi tra dict, hay khi in kết quả? Điều gì xảy ra nếu chỉ chuẩn hóa khi in?
- Sau khi sửa, thứ tự khóa trong `counts` là gì với nhật ký mẫu? Vì sao `drivers_reaching` không cần sắp xếp mà vẫn cho thứ tự ổn định?
- Ghi năm bộ dữ liệu thử: nhật ký rỗng; một dòng; cùng một mã viết ba kiểu; ngưỡng thưởng bằng đúng số chuyến; không ai đạt thưởng. Kèm kết quả mong đợi.
- Bộ nhớ phụ của `count_trips` sau khi sửa là bao nhiêu theo k? Vì sao đổi bộ nhớ lấy tốc độ ở đây là đáng?

**(2) Sửa lỗi**

- Sửa `count_trips` trong `dem_chuyen.py`. Không đổi tên hàm, tham số; không sửa `normalize`.
- Nhật ký 200.000 dòng của 40.000 tài xế phải đếm xong trong 2 giây.
- Chạy `python dem_chuyen.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session13_Ex05`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-13-bang-bam/bai-05 rồi chép các tệp vào kho: `dem_chuyen.py`, `test_dem_chuyen.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `dem_chuyen.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
