# Lỗi máy gom đơn đứng yên khi tra mã tuyến ở GHN

### 1. Bối cảnh nghiệp vụ

![Ca trực đêm: máy gom đơn đứng yên giữa chừng, không báo lỗi; kiện tuyến giữa list vẫn gom được.](minh_hoa.png)

*Ca trực đêm: máy gom đơn đứng yên giữa chừng, không báo lỗi; kiện tuyến giữa list vẫn gom được.*

Bạn là kỹ sư phần mềm trong nhóm điều phối của Giao Hàng Nhanh (GHN).

Mỗi tối, hệ thống **gom đơn** xếp các kiện của ngày hôm sau vào tuyến giao. Mỗi kiện mang mã tuyến dạng `"Q1-07"` (mã quận, gạch nối, hai chữ số), và list **mã tuyến đang hoạt động** của bưu cục được giữ **đã xếp tăng dần**. Với mỗi kiện, máy gom đơn gọi `find_route(routes, route)` để lấy vị trí tuyến; mã tuyến không có (tuyến đã đóng, nhập sai) thì kiện vào hàng chờ xử lý tay.

Đặc tả `find_route(routes, route)` theo tìm kiếm nhị phân của Lesson 02:

- Đầu vào: list mã tuyến đã xếp tăng dần (có thể rỗng) và mã cần tìm.
- Đầu ra: vị trí của mã, hoặc `None`.
- Giải thuật: B1 `lo = 0`, `hi = len(routes) - 1`; B2 `lo > hi` thì trả `None`; B3 tính `mid`, `routes[mid] == route` thì trả `mid`; B4 `routes[mid] < route` thì `lo = mid + 1`, ngược lại `hi = mid - 1`, quay lại B2.
- Hàm **luôn dừng**: sau mỗi vòng chưa tìm thấy, đoạn từ `lo` đến `hi` phải ngắn đi ít nhất một phần tử.

Kịch bản kiểm tra (đoạn cuối tệp): 6 tuyến của bưu cục Tân Bình; tra lần lượt `Q1-07`, `BT-02` (tuyến đầu), `Q1-01`, `TD-11` (tuyến cuối), `Q2-04` (không có) và `AA-00` (nhỏ hơn mọi mã).

Kết quả đúng cần hiển thị:

```plaintext
Tuyến Q1-07 -> 2
Tuyến BT-02 -> 0
Tuyến Q1-01 -> 1
Tuyến TD-11 -> 5
Tuyến Q2-04 -> None
Tuyến AA-00 -> None
```

### 2. Vấn đề hiện tại

Ca trực đêm phản ánh:

- Máy gom đơn **đứng yên** giữa chừng, không báo lỗi, không in thêm dòng nào; phải khởi động lại máy và gom tay hàng nghìn kiện.
- Kiện của tuyến `Q1-07` (nằm giữa list) luôn gom được, nên đợt kiểm thử trước chỉ dùng tuyến này đã báo đạt.
- Một kỹ sư thử sửa một dòng, máy chạy qua được vài tuyến rồi lại đứng yên ở tuyến khác.

Nhắc lại kiến thức (Lesson 03):

- Câu hỏi 3 khi soát lỗi: đoạn có **ngắn đi ít nhất một phần tử** sau mỗi vòng không? Trả lời "không" thì vòng lặp không dừng.
- Khi đoạn còn hai phần tử, `mid` luôn bằng `lo` (chia lấy phần nguyên làm tròn xuống); khi đoạn còn một phần tử, `mid == lo == hi`.
- `routes[mid]` đã xét và khác `route`, nên bỏ luôn `mid`: `lo = mid + 1` hoặc `hi = mid - 1`.
- Khi thử hàm có thể treo, dùng giới hạn số vòng hoặc giới hạn thời gian để thấy `lo`, `hi` đứng yên.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `gom_tuyen.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def find_route(routes, route):
    # Tìm nhị phân mã tuyến trong list mã tuyến đã xếp tăng dần; trả vị trí hoặc None.
    lo = 0
    hi = len(routes) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if routes[mid] == route:
            return mid
        elif routes[mid] < route:
            lo = mid
        else:
            hi = mid
    return None


if __name__ == "__main__":
    routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]
    for route in ["Q1-07", "BT-02", "Q1-01", "TD-11", "Q2-04", "AA-00"]:
        print("Tuyến", route, "->", find_route(routes, route))
```

Kết quả hiển thị trên Console:

```plaintext
Tuyến Q1-07 -> 2
Tuyến BT-02 -> 0
Tuyến Q1-01 -> 1
(chương trình đứng yên, không in thêm gì; phải bấm Ctrl + C để dừng)
```

Đối chiếu với kết quả đúng: ba lần tra đầu ra đúng, đến tuyến `TD-11` (tuyến cuối) thì chương trình đứng yên. Mọi tuyến của kịch bản đều có trong list hoặc là mã hợp lệ, list đã xếp tăng dần, nên lỗi nằm ở cách `find_route` thu hẹp đoạn.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay `find_route(routes, "TD-11")` của mã hiện tại với giới hạn 5 vòng: ghi `lo`, `hi`, `mid`, `routes[mid]`, quyết định và độ dài đoạn mỗi vòng.
- Câu hỏi soát lỗi nào trả lời "không"? Từ vòng nào? Dòng lệnh nào gây ra?
- Chỉ sửa dòng tìm được ở câu 2, chạy tay `find_route(routes, "AA-00")`: hàm có dừng không? Ghi các vòng, chỉ ra dòng lỗi thứ hai.
- Vì sao tra `Q1-07`, `BT-02` và `Q1-01` không bị treo dù mã chứa cả hai lỗi?
- Chứng minh bằng lời: sau khi sửa, mỗi vòng chưa tìm thấy làm độ dài đoạn `hi - lo + 1` giảm ít nhất 1, nên hàm luôn dừng.
- Với list 500 tuyến, sau khi sửa hàm cần nhiều nhất bao nhiêu vòng? Giải thích.
- Độ phức tạp thời gian và bộ nhớ phụ của `find_route`.
- Ghi sáu bộ dữ liệu thử: list rỗng; một tuyến (nhỏ hơn, lớn hơn); hai tuyến (tìm từng tuyến); tuyến đầu; tuyến cuối; mã không có. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `find_route` trong `gom_tuyen.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng `in`, `index()`, module `bisect`.
- Không sửa đoạn chạy thử.
- Chạy `python gom_tuyen.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 4 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session19_Ex05`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-19-tim-kiem-va-tim-kiem-nhi-phan/bai-05 rồi chép các tệp vào kho: `gom_tuyen.py`, `test_gom_tuyen.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `gom_tuyen.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
