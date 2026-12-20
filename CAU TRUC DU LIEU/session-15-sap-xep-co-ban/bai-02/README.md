# Lỗi bảng "Giao nhanh nhất" của shipper Lazada

### 1. Bối cảnh nghiệp vụ

![Shipper thấy đơn xa đứng trước đơn gần, còn máy chủ quá tải vì hàm xếp không chịu dừng sớm.](minh_hoa.png)

*Shipper thấy đơn xa đứng trước đơn gần, còn máy chủ quá tải vì hàm xếp không chịu dừng sớm.*

Bạn là kỹ sư phần mềm trong nhóm giao hàng của Lazada.

Mỗi điểm giao hàng có một bảng **"Giao nhanh nhất"**: list thời gian giao dự kiến (phút) của các đơn đang chờ, xếp tăng dần để shipper lấy đơn gần nhất trước. Bảng được xếp lại sau mỗi đợt đơn mới. Phần lớn thời gian bảng **đã gần đúng thứ tự**: chỉ một vài đơn mới chen vào. Vì vậy nhóm chọn Bubble sort có **cờ dừng sớm** (Lesson 02): gặp một lượt không đổi chỗ thì dừng ngay.

Hàm `bubble_sort(minutes)` theo đặc tả:

- Xếp tại chỗ list `minutes` tăng dần; list có thể rỗng, có thể có giá trị trùng.
- Trả về **số lượt** đã chạy để màn hình giám sát theo dõi; list rỗng hoặc một phần tử thì 0 lượt.
- Giải thuật: B1 coi cả list là phần chưa xếp; B2 phần chưa xếp còn một phần tử thì dừng; B3 hạ cờ đổi chỗ; B4 đi qua **từng cặp kề nhau** của phần chưa xếp, từ đầu tới cuối, cặp nào sai thứ tự thì đổi chỗ và bật cờ; B5 cờ vẫn hạ thì dừng; B6 bớt phần tử cuối, quay lại B2.

Với bảng đã xếp sẵn, hàm chỉ cần **1 lượt** để biết là xong; với bảng chỉ lệch một cặp kề nhau, hàm cần **2 lượt**.

Kịch bản kiểm tra (đoạn cuối tệp): một list đơn mới lộn xộn; bảng hôm qua có một đơn 20 phút chen sai chỗ; một bảng đã xếp.

Kết quả đúng cần hiển thị:

```plaintext
Đơn mới trong ngày: [15, 20, 25, 35, 40, 50] | số lượt: 4
Bảng hôm qua + 1 đơn chen: [10, 15, 20, 25, 30, 45, 60] | số lượt: 2
Bảng đã xếp: số lượt 1
```

### 2. Vấn đề hiện tại

Shipper và nhóm vận hành phản ánh:

- Bảng "Giao nhanh nhất" đôi khi để đơn 25 phút nằm cuối bảng, sau cả đơn 50 phút.
- Màn hình giám sát báo hàm luôn chạy gần hết số lượt tối đa, kể cả khi bảng chỉ lệch một đơn; giờ cao điểm máy chủ quá tải.
- Bảng đã xếp sẵn thì hàm báo 1 lượt, đúng như mong đợi, nên nhóm tưởng cờ dừng sớm đã chạy tốt.

Nhắc lại kiến thức (Lesson 02):

- Một lượt phải xét **mọi cặp kề nhau** của phần chưa xếp; hết lượt, phần tử lớn nhất của phần đó mới chắc chắn "nổi" về cuối.
- Cờ đổi chỗ phải được **hạ lại ở đầu mỗi lượt**; nếu không, một lần bật ở lượt trước làm cờ bật mãi.
- Với n phần tử, ở lượt `i` (đếm từ 0) phần chưa xếp có `n - i` phần tử, tức `n - 1 - i` cặp kề nhau.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `giao_nhanh.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def bubble_sort(minutes):
    # Xếp tại chỗ list thời gian giao (phút) tăng dần bằng Bubble sort có cờ dừng sớm.
    # Trả về số lượt đã chạy, để màn hình giám sát biết hàm có dừng sớm hay không.
    n = len(minutes)
    passes = 0
    swapped = False
    for i in range(n - 1):
        passes += 1
        for j in range(n - 2 - i):
            if minutes[j] > minutes[j + 1]:
                minutes[j], minutes[j + 1] = minutes[j + 1], minutes[j]
                swapped = True
        if not swapped:
            break
    return passes


if __name__ == "__main__":
    today = [35, 20, 50, 15, 40, 25]
    passes = bubble_sort(today)
    print("Đơn mới trong ngày:", today, "| số lượt:", passes)
    board = [10, 15, 25, 20, 30, 45, 60]
    passes = bubble_sort(board)
    print("Bảng hôm qua + 1 đơn chen:", board, "| số lượt:", passes)
    done = [5, 10, 15]
    print("Bảng đã xếp: số lượt", bubble_sort(done))
```

Kết quả hiển thị trên Console:

```plaintext
Đơn mới trong ngày: [15, 20, 35, 40, 50, 25] | số lượt: 5
Bảng hôm qua + 1 đơn chen: [10, 15, 20, 25, 30, 45, 60] | số lượt: 6
Bảng đã xếp: số lượt 1
```

Đối chiếu với kết quả đúng: list đơn mới còn sai thứ tự (đơn 25 phút nằm cuối, sau đơn 50 phút); bảng chỉ lệch một đơn mà chạy 6 lượt thay vì 2. Riêng bảng đã xếp vẫn báo đúng 1 lượt, vì cờ chưa từng được bật.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại trên `[35, 20, 50, 15, 40, 25]`: ở lượt 1, những cặp nào được so sánh? Sau lượt 1, phần tử lớn nhất (50) đã về cuối chưa? Đơn 25 phút nằm ở đâu sau mỗi lượt?
- Dòng nào làm mỗi lượt bỏ sót một cặp? Vì sao lỗi này đôi khi không làm sai kết quả (ví dụ với bảng chỉ lệch một đơn)?
- Dòng nào làm hàm không dừng sớm? Ghi giá trị của `swapped` cuối mỗi lượt khi chạy mã hiện tại trên bảng `[10, 15, 25, 20, 30, 45, 60]`.
- Vì sao bảng đã xếp `[5, 10, 15]` vẫn báo đúng 1 lượt dù cờ đặt sai chỗ?
- Mỗi lỗi ứng với bước nào (B1 đến B6)?
- Sau khi sửa, chạy tay bảng `[10, 15, 25, 20, 30, 45, 60]`: số lần đổi chỗ ở lượt 1, lượt 2, và vì sao dừng ở lượt 2.
- Với n đơn đã xếp sẵn, hàm đúng tốn bao nhiêu phép so sánh? Với n đơn xếp ngược? Tính cho n = 1.000.
- Ghi bốn bộ dữ liệu thử: list rỗng; đã xếp; lệch đúng một cặp kề nhau; xếp ngược. Kèm kết quả và số lượt mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `bubble_sort` trong `giao_nhanh.py` đúng đặc tả. Không đổi tên hàm, tham số, giá trị trả về; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python giao_nhanh.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex02`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-02 rồi chép các tệp vào kho: `giao_nhanh.py`, `test_giao_nhanh.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `giao_nhanh.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
