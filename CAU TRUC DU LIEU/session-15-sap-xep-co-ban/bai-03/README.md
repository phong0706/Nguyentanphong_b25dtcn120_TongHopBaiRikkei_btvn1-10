# Lỗi bảng "Shop cần hỗ trợ" theo điểm uy tín của Lazada

### 1. Bối cảnh nghiệp vụ

![Shop điểm thấp nhất không bao giờ lên đầu bảng, còn vài điểm biến mất; kỹ sư phải xem vòng chèn ghi đè ở đâu.](minh_hoa.png)

*Shop điểm thấp nhất không bao giờ lên đầu bảng, còn vài điểm biến mất; kỹ sư phải xem vòng chèn ghi đè ở đâu.*

Bạn là kỹ sư phần mềm trong nhóm quản lý người bán của Lazada.

Mỗi shop có **điểm uy tín** từ 0 đến 100, tính từ tỉ lệ giao đúng hạn, tỉ lệ hủy đơn và đánh giá của khách. Trang "Shop cần hỗ trợ" hiện các shop theo điểm tăng dần để nhân viên gọi cho shop điểm thấp nhất trước. Shop mới được thêm vào cuối bảng **đã xếp**, rồi bảng được xếp lại; vì gần như lúc nào cũng chỉ có một phần tử lệch, nhóm chọn Insertion sort (Lesson 03).

Hàm `insertion_sort(scores)` theo đặc tả:

- Xếp tại chỗ list `scores` tăng dần, không trả về gì; list có thể rỗng, có thể có điểm trùng.
- Giải thuật: B1 coi phần tử đầu là phần đã xếp; B2 phần chưa xếp hết phần tử thì dừng; B3 lấy phần tử đầu của phần chưa xếp, **giữ lại** làm giá trị đang chèn; B4 đi từ cuối phần đã xếp sang trái, phần tử nào lớn hơn giá trị đang chèn thì dịch sang phải một ô, gặp phần tử không lớn hơn **hoặc đi hết list** thì dừng; B5 đặt giá trị đang chèn vào ô trống; B6 quay lại B2.

Kịch bản kiểm tra (đoạn cuối tệp): xếp năm điểm 78, 92, 85, 64, 97; rồi thêm một shop mới 55 điểm vào cuối bảng đã xếp `[61, 70, 84, 90]` và xếp lại. Shop mới có điểm thấp nhất, nên phải lên **đầu** bảng.

Kết quả đúng cần hiển thị:

```plaintext
Điểm uy tín tăng dần: [64, 78, 85, 92, 97]
Bảng sau khi thêm shop mới 55 điểm: [55, 61, 70, 84, 90]
```

### 2. Vấn đề hiện tại

Nhân viên hỗ trợ người bán phản ánh:

- Trang "Shop cần hỗ trợ" có lúc hiện cùng một điểm hai, ba lần, còn vài shop biến mất khỏi bảng.
- Shop mới có điểm thấp nhất không bao giờ lên đầu bảng, nên không ai gọi cho shop đó.
- Thử với bảng đã xếp sẵn thì kết quả đúng, nên lỗi lọt qua đợt kiểm thử.

Nhắc lại kiến thức (Lesson 03):

- Lần dịch đầu tiên ghi vào chính ô đang giữ giá trị cần chèn; giá trị đó phải được lưu ra biến trước.
- Vòng dịch có hai lối ra: gặp phần tử không lớn hơn, hoặc đã đi qua ô 0. Điều kiện `j >= 0` đứng trước để không đọc `scores[-1]`.
- Luôn thử một list mà phần tử nhỏ nhất **không** nằm ở đầu.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `diem_uy_tin.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def insertion_sort(scores):
    # Xếp tại chỗ list điểm uy tín tăng dần bằng Insertion sort.
    # Mỗi lượt: chèn phần tử thứ i vào đúng chỗ trong phần đã xếp bên trái.
    for i in range(1, len(scores)):
        j = i - 1
        while j > 0 and scores[j] > scores[i]:
            scores[j + 1] = scores[j]
            j -= 1
        scores[j + 1] = scores[i]


if __name__ == "__main__":
    scores = [78, 92, 85, 64, 97]
    insertion_sort(scores)
    print("Điểm uy tín tăng dần:", scores)
    board = [61, 70, 84, 90]
    board.append(55)
    insertion_sort(board)
    print("Bảng sau khi thêm shop mới 55 điểm:", board)
```

Kết quả hiển thị trên Console:

```plaintext
Điểm uy tín tăng dần: [78, 92, 92, 92, 97]
Bảng sau khi thêm shop mới 55 điểm: [61, 70, 84, 90, 90]
```

Đối chiếu với kết quả đúng: 85 và 64 mất, 92 xuất hiện ba lần; ở bảng thứ hai, shop mới 55 điểm mất hẳn và 90 xuất hiện hai lần thay vì 55 lên đầu bảng.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại trên `[78, 92, 85, 64, 97]`: với mỗi lượt `i`, ghi giá trị `scores[i]` trước và sau lần dịch đầu tiên, các ô bị dịch và list sau lượt.
- Dòng nào làm giá trị cần chèn bị mất? Vì sao chỉ mất khi có ít nhất một lần dịch?
- Dòng nào làm không phần tử nào được chèn lên ô 0? Chạy tay lượt chèn 55 vào `[61, 70, 84, 90]` với điều kiện hiện tại.
- Mỗi lỗi ứng với bước nào (B3, B4, B5)?
- Sau khi sửa, lượt chèn 55 dịch bao nhiêu phần tử và vòng dịch dừng vì lối ra nào?
- Nếu viết điều kiện thành `scores[j] > key and j >= 0` (đảo thứ tự hai vế) thì chuyện gì xảy ra khi chèn 55?
- Bảng đã xếp có n shop, thêm một shop mới vào cuối: hàm đúng tốn nhiều nhất và ít nhất bao nhiêu phép so sánh?
- Ghi bốn bộ dữ liệu thử: list rỗng; một phần tử; điểm trùng; phần tử nhỏ nhất ở cuối. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `insertion_sort` trong `diem_uy_tin.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python diem_uy_tin.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex03`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-03 rồi chép các tệp vào kho: `diem_uy_tin.py`, `test_diem_uy_tin.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `diem_uy_tin.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
