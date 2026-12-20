# Lỗi hàm kiểm tra bảng xếp hạng chuyến của FUTA

### 1. Bối cảnh nghiệp vụ

![Hàm kiểm tra báo sai bảng đúng, bỏ lọt bảng sai giờ, và làm ứng dụng dừng với tuyến một chuyến.](minh_hoa.png)

*Hàm kiểm tra báo sai bảng đúng, bỏ lọt bảng sai giờ, và làm ứng dụng dừng với tuyến một chuyến.*

Bạn là kỹ sư phần mềm trong nhóm kiểm thử của FUTA Bus Lines (xe Phương Trang).

Màn hình "Giá thấp đến cao" nhận bảng chuyến đã xếp từ nhiều máy chủ (mỗi vùng một máy chủ). Sau một lần cập nhật, có máy chủ trả bảng sai thứ tự. Trước khi hiển thị, ứng dụng gọi `check_ranking(ranking)` để **phát hiện bảng sai** và ghi nhật ký máy chủ lỗi.

Mỗi chuyến là tuple `(giờ khởi hành, giá, mã chuyến)`. Quy tắc của bảng: **giá tăng dần; cùng giá thì giờ sớm trước**. Hai chuyến cùng giá cùng giờ (hai xe chạy song song) được đứng theo thứ tự bất kỳ.

Đặc tả `check_ranking(ranking)`:

- Xét **từng cặp kề nhau**; gặp cặp đầu tiên vi phạm quy tắc thì trả `Sai ở vị trí k: <mã trước> đứng trước <mã sau>`, với k là vị trí (đếm từ 1) của chuyến đứng trước trong cặp.
- Không có cặp vi phạm thì trả `Đúng thứ tự`. Bảng rỗng hoặc một chuyến luôn đúng thứ tự.
- Không sửa `ranking`, không xếp lại bảng.

Kịch bản kiểm tra (đoạn cuối tệp): bảng của máy chủ A đúng; máy chủ B đặt chuyến 09:15 trước chuyến 05:30 cùng giá 250; máy chủ C đặt chuyến 290 nghìn trước chuyến 275 nghìn; và một tuyến chỉ có một chuyến.

Kết quả đúng cần hiển thị:

```plaintext
Máy chủ A: Đúng thứ tự
Máy chủ B: Sai ở vị trí 1: FT103 đứng trước FT101
Máy chủ C: Sai ở vị trí 2: FT108 đứng trước FT110
Tuyến một chuyến: Đúng thứ tự
```

### 2. Vấn đề hiện tại

Nhóm vận hành phản ánh:

- Bảng đúng của máy chủ A bị báo sai ở hai chuyến cùng giá 250 nghìn.
- Một nhân viên thử sửa nhanh `>=` thành `>`: máy chủ A hết bị báo sai, nhưng bảng sai giờ của máy chủ B lại lọt qua.
- Tuyến chỉ có một chuyến làm ứng dụng dừng, và bảng đúng của máy chủ A cũng làm ứng dụng dừng nếu không có cặp nào bị báo sai trước đó.

Nhắc lại kiến thức (Lesson 04):

- Hai tiêu chí: tiêu chí chính (giá) quyết định trước; **bằng nhau mới xét tiêu chí phụ** (giờ). So hai tuple `(giá, giờ)` làm đúng việc này.
- n phần tử có n − 1 cặp kề nhau.
- Bằng nhau ở cả hai tiêu chí là hợp lệ; chỉ khi đứng trước **lớn hơn** đứng sau mới là sai.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `kiem_tra_xep_hang.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def check_ranking(ranking):
    # Kiểm tra bảng (giờ, giá, mã) theo quy tắc giá tăng, cùng giá giờ sớm trước; trả thông báo.
    for k in range(len(ranking)):
        a, b = ranking[k], ranking[k + 1]
        if a[1] >= b[1]:
            return "Sai ở vị trí %d: %s đứng trước %s" % (k + 1, a[2], b[2])
    return "Đúng thứ tự"


if __name__ == "__main__":
    # (giờ khởi hành, giá nghìn đồng, mã chuyến): bảng do các máy chủ khác nhau trả về
    dung = [("05:30", 250, "FT101"), ("09:15", 250, "FT103"), ("10:00", 275, "FT110"), ("06:30", 290, "FT108")]
    sai_gio = [("09:15", 250, "FT103"), ("05:30", 250, "FT101"), ("10:00", 275, "FT110")]
    sai_gia = [("05:30", 250, "FT101"), ("06:30", 290, "FT108"), ("10:00", 275, "FT110")]
    print("Máy chủ A:", check_ranking(dung))
    print("Máy chủ B:", check_ranking(sai_gio))
    print("Máy chủ C:", check_ranking(sai_gia))
    print("Tuyến một chuyến:", check_ranking([("07:00", 310, "FT102")]))
```

Kết quả hiển thị trên Console:

```plaintext
Máy chủ A: Sai ở vị trí 1: FT101 đứng trước FT103
Máy chủ B: Sai ở vị trí 1: FT103 đứng trước FT101
Máy chủ C: Sai ở vị trí 2: FT108 đứng trước FT110
Traceback (most recent call last):
  ...
    a, b = ranking[k], ranking[k + 1]
IndexError: list index out of range
```

Đối chiếu với kết quả đúng: máy chủ A bị báo sai ở hai chuyến cùng giá 250; máy chủ B cũng bị báo sai nhưng vì lý do sai (giá bằng nhau chứ không phải giờ sai thứ tự); máy chủ C đúng; tuyến một chuyến làm chương trình dừng với `IndexError`.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại trên bảng của máy chủ A và tuyến một chuyến: ghi từng `k`, cặp được so và kết quả.
- Dòng nào làm bảng đúng của máy chủ A bị báo sai? Quy tắc nào của đặc tả bị hiểu sai?
- Dòng nào gây `IndexError`? Vì sao với máy chủ B, C hàm không báo lỗi Python dù cùng vòng lặp?
- Sau khi đổi `>=` thành `>`, máy chủ B có còn bị phát hiện không? Vì sao? Điều kiện nào còn thiếu?
- Viết điều kiện đúng bằng so sánh tuple và bằng `if` lồng nhau; chạy tay cả hai trên máy chủ B.
- Mỗi lỗi ảnh hưởng tới loại bảng nào: bảng đúng, bảng sai giờ, bảng sai giá, bảng rỗng, bảng một chuyến?
- Số phép so sánh cặp nhiều nhất với bảng n chuyến; độ phức tạp thời gian. So với cách "xếp lại bằng `sorted` rồi so hai list" về thời gian và bộ nhớ phụ.
- Ghi bốn bộ dữ liệu thử: bảng rỗng; hai chuyến trùng cả giá lẫn giờ; cặp sai ở cuối bảng; cặp sai ở đầu bảng. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `check_ranking` trong `kiem_tra_xep_hang.py` đúng đặc tả. Không đổi tên hàm, tham số, thông báo; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python kiem_tra_xep_hang.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex08`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-08 rồi chép các tệp vào kho: `kiem_tra_xep_hang.py`, `test_kiem_tra_xep_hang.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `kiem_tra_xep_hang.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
