# Lỗi chèn đơn vào lịch lấy hàng sai thứ tự đặt của GHN

### 1. Bối cảnh nghiệp vụ

![Shop đặt trước bị lấy hàng sau shop đặt sau cùng giờ; đơn muộn nhất lại nằm giữa lịch.](minh_hoa.png)

*Shop đặt trước bị lấy hàng sau shop đặt sau cùng giờ; đơn muộn nhất lại nằm giữa lịch.*

Bạn là kỹ sư phần mềm trong nhóm lấy hàng của Giao Hàng Nhanh (GHN).

Shop đặt **giờ lấy hàng** trên ứng dụng. Lịch lấy hàng của một tài xế là list tuple `(giờ, mã đơn)` **đã xếp tăng dần theo giờ** dạng `"HH:MM"`. Tài xế đi lấy theo đúng thứ tự trong list. Quy định công bằng: **cùng giờ thì đơn đặt trước được lấy trước**, nên đơn mới đặt trùng giờ phải đứng **sau** mọi đơn cùng giờ đã có.

Nhóm tự viết biến thể tìm kiếm nhị phân (Lesson 04) cho việc chèn:

- `upper_position(times, t)`: chỉ số nhỏ nhất `i` có `times[i] > t` (lớn hơn **hẳn**); mọi phần tử đều nhỏ hơn hoặc bằng `t` thì trả `len(times)`. Đây chính là việc `bisect_right` làm. Giải thuật: B1 `lo = 0`, `hi = len(times) - 1`, `ket_qua = len(times)`; B2 `lo > hi` thì trả `ket_qua`; B3 tính `mid`, `times[mid] > t` thì ghi `ket_qua = mid`, `hi = mid - 1`; B4 ngược lại `lo = mid + 1`; quay lại B2.
- `book(slots, time, code)`: lấy list giờ, tìm vị trí bằng `upper_position`, chèn tuple mới vào đúng vị trí, trả vị trí đã chèn. Hàm sửa trực tiếp `slots`.

Kịch bản kiểm tra (đoạn cuối tệp): lịch có 5 đơn, hai đơn cùng 09:00; lần lượt có bốn đơn mới: `GH106` lúc 09:00 (trùng), `GH107` lúc 07:30 (sớm hơn mọi đơn), `GH108` lúc 11:00 (muộn hơn mọi đơn), `GH109` lúc 10:30 (trùng đơn cuối). In vị trí chèn từng đơn và thứ tự lấy hàng cuối cùng.

Kết quả đúng cần hiển thị:

```plaintext
Đặt GH106 lúc 09:00 -> vị trí 4
Đặt GH107 lúc 07:30 -> vị trí 0
Đặt GH108 lúc 11:00 -> vị trí 7
Đặt GH109 lúc 10:30 -> vị trí 7
Thứ tự lấy hàng: GH107, GH101, GH102, GH103, GH104, GH106, GH105, GH109, GH108
```

### 2. Vấn đề hiện tại

Tài xế và shop phản ánh:

- Shop đặt lấy hàng lúc 09:00 từ tối hôm trước bị lấy **sau** shop vừa đặt cùng giờ sáng nay; nhiều shop khiếu nại vì không công bằng.
- Một kỹ sư thử đổi dấu so sánh: đơn mới 09:00 lại nhảy ra **sau** đơn 10:30, và đơn 10:30 mới đặt nằm **sau** đơn 11:00, tài xế phải quay đầu.
- Đơn đặt lúc 07:30 xếp đúng ở đầu lịch, nên đợt kiểm thử trước báo đạt.

Nhắc lại kiến thức (Lesson 02, Lesson 04):

- `bisect_left` chèn **trước** các phần tử bằng, `bisect_right` chèn **sau**. Biến thể tự viết của Lesson 04 dùng `>=` cho vị trí chèn trước; muốn chèn sau thì điều kiện phải là gì?
- Đoạn còn phần tử khi `lo <= hi`; thiếu dấu bằng thì vòng cuối, khi đoạn còn đúng một phần tử, không được xét.
- Kiểm thử ở biên: giá trị trùng, nhỏ hơn mọi phần tử, lớn hơn mọi phần tử, trùng phần tử cuối, lịch rỗng.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `lich_lay_hang.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def upper_position(times, t):
    # Chỉ số nhỏ nhất i có times[i] > t, hoặc len(times); times đã xếp tăng dần.
    lo = 0
    hi = len(times) - 1
    ket_qua = len(times)
    while lo < hi:
        mid = (lo + hi) // 2
        if times[mid] >= t:
            ket_qua = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ket_qua


def book(slots, time, code):
    # Chèn (time, code) vào lịch đã xếp theo giờ; cùng giờ thì đơn đặt sau đứng sau. Trả vị trí đã chèn.
    times = [s[0] for s in slots]
    i = upper_position(times, time)
    slots.insert(i, (time, code))
    return i


if __name__ == "__main__":
    slots = [("08:00", "GH101"), ("08:30", "GH102"), ("09:00", "GH103"), ("09:00", "GH104"), ("10:30", "GH105")]
    for time, code in [("09:00", "GH106"), ("07:30", "GH107"), ("11:00", "GH108"), ("10:30", "GH109")]:
        print("Đặt", code, "lúc", time, "-> vị trí", book(slots, time, code))
    print("Thứ tự lấy hàng:", ", ".join(code for _, code in slots))
```

Kết quả hiển thị trên Console:

```plaintext
Đặt GH106 lúc 09:00 -> vị trí 2
Đặt GH107 lúc 07:30 -> vị trí 0
Đặt GH108 lúc 11:00 -> vị trí 7
Đặt GH109 lúc 10:30 -> vị trí 6
Thứ tự lấy hàng: GH107, GH101, GH102, GH106, GH103, GH104, GH109, GH105, GH108
```

Đối chiếu với kết quả đúng: đơn `GH106` chen lên trước hai đơn 09:00 đặt trước nó; đơn `GH109` (10:30) cũng đứng trước `GH105` cùng giờ đặt trước nó. List giờ ban đầu đã xếp tăng dần, nên lỗi nằm trong `upper_position`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `upper_position` của mã hiện tại với `t = "09:00"` trên list giờ ban đầu: ghi từng vòng `lo`, `hi`, `mid`, `times[mid]`, `ket_qua`. Kết quả là mấy, đúng phải là mấy?
- Dòng điều kiện nào làm đơn mới chen lên trước đơn cùng giờ? Hàm hiện tại đang tính vị trí chèn kiểu `bisect_left` hay `bisect_right`?
- Chỉ sửa dòng ở câu 2, chạy tay lần đặt `GH106` lúc 09:00 trên lịch ban đầu: vòng lặp dừng khi nào, phần tử nào chưa được xét, hàm trả gì? Chỉ ra lỗi thứ hai.
- Vì sao đơn 07:30 vẫn xếp đúng dù mã chứa cả hai lỗi?
- Chạy tay bản đã sửa với `t = "10:30"` trên lịch trước lần đặt `GH109`.
- Độ phức tạp thời gian của `book`: tìm vị trí tốn bao nhiêu, dựng list giờ tốn bao nhiêu, chèn tốn bao nhiêu? Đề xuất một cách bớt chi phí dựng list giờ mỗi lần.
- Nếu quy định đổi thành "cùng giờ thì đơn đặt sau được lấy trước", bạn sửa dòng nào?
- Ghi năm bộ dữ liệu thử: lịch rỗng; giờ trùng; sớm hơn mọi đơn; muộn hơn mọi đơn; trùng đơn cuối. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `upper_position` trong `lich_lay_hang.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng module `bisect`, `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python lich_lay_hang.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 4 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex08`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-08 rồi chép các tệp vào kho: `lich_lay_hang.py`, `test_lich_lay_hang.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `lich_lay_hang.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
