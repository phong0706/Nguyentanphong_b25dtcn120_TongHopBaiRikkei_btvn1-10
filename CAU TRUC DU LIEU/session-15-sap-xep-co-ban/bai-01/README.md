# Lỗi nút "Giá thấp đến cao" trên trang tìm kiếm Lazada

### 1. Bối cảnh nghiệp vụ

![Khách bấm "Giá thấp đến cao" nhưng món rẻ nhất vẫn nằm cuối trang; kỹ sư phải xem hàm chọn giá nhỏ nhất đang bỏ sót ở đâu.](minh_hoa.png)

*Khách bấm "Giá thấp đến cao" nhưng món rẻ nhất vẫn nằm cuối trang; kỹ sư phải xem hàm chọn giá nhỏ nhất đang bỏ sót ở đâu.*

Bạn là kỹ sư phần mềm trong nhóm tìm kiếm sản phẩm của Lazada, sàn thương mại điện tử.

Khi khách tìm một món hàng, trang kết quả có nút **"Giá thấp đến cao"**. Nhóm của bạn viết hàm `selection_sort(prices)` để xếp list giá (nghìn đồng) của các sản phẩm trên trang. Nhóm tự viết hàm thay vì gọi `sort()` vì hàm này còn dùng cho máy bán hàng tự động của kho, nơi đội nền tảng muốn kiểm soát từng bước đổi chỗ và đếm được số phép so sánh.

Hàm được viết theo đặc tả sau (Lesson 01):

- Đầu vào: list giá `prices`, có thể rỗng, có thể có giá trùng.
- Đầu ra: chính list đó, xếp tăng dần **tại chỗ**; hàm không trả về gì (`None`).
- Giải thuật: B1 coi cả list là phần chưa xếp; B2 phần chưa xếp còn một phần tử thì dừng; B3 tìm phần tử nhỏ nhất **của phần chưa xếp**: coi phần tử đầu của phần chưa xếp là nhỏ nhất, xét lần lượt **mọi** phần tử sau nó, gặp phần tử nhỏ hơn thì nhớ vị trí; B4 đổi chỗ phần tử nhỏ nhất với phần tử đầu của phần chưa xếp; B5 bớt phần tử đầu, quay lại B2.

Trang kết quả phải giữ list gốc theo thứ tự đăng bán (để nút "Liên quan nhất" vẫn dùng được), nên đoạn chạy thử chép list trước rồi mới xếp bản chép.

Kịch bản kiểm tra (đoạn cuối tệp): tám sản phẩm có giá 259, 99, 149, 389, 129, 99, 459, 75 theo thứ tự đăng bán; in list gốc, list sau khi xếp và ba giá thấp nhất để hiện trên dải "Giá tốt".

Kết quả đúng cần hiển thị:

```plaintext
Giá theo thứ tự đăng bán: [259, 99, 149, 389, 129, 99, 459, 75]
Giá thấp đến cao: [75, 99, 99, 129, 149, 259, 389, 459]
3 giá thấp nhất: [75, 99, 99]
```

### 2. Vấn đề hiện tại

Khách hàng và nhóm vận hành phản ánh:

- Bấm "Giá thấp đến cao" nhưng sản phẩm rẻ nhất (75 nghìn) vẫn nằm cuối trang.
- Dải "Giá tốt" hiện món 459 nghìn, món đắt nhất trang, ở vị trí đầu tiên.
- Khi thử với vài trang đã gần đúng thứ tự, kết quả lại đúng, nên lỗi lọt qua đợt kiểm thử trước.

Nhắc lại kiến thức (Lesson 01):

- Mỗi lượt chỉ tìm trong **phần chưa xếp**; phần đã xếp ở bên trái không được đụng lại.
- Vòng tìm nhỏ nhất phải xét tới **phần tử cuối** của list.
- Kiểm tra một kết quả sắp xếp phải xem cả thứ tự lẫn các phần tử. Luôn thử thêm một list có phần tử nhỏ nhất nằm cuối.

### 3. Mã nguồn hiện tại (Legacy Code)

Toàn bộ tệp `loc_gia.py` trong thư mục khởi đầu (đoạn cuối tệp là kịch bản chạy thử):

```python
def selection_sort(prices):
    # Sắp xếp tại chỗ list giá tăng dần bằng Selection sort.
    # Mỗi lượt: tìm vị trí giá nhỏ nhất của phần chưa xếp, đổi chỗ với phần tử đầu của phần đó.
    n = len(prices)
    for i in range(n - 1):
        min_index = 0
        for j in range(i + 1, n - 1):
            if prices[j] < prices[min_index]:
                min_index = j
        prices[i], prices[min_index] = prices[min_index], prices[i]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75]
    ranking = prices.copy()
    selection_sort(ranking)
    print("Giá theo thứ tự đăng bán:", prices)
    print("Giá thấp đến cao:", ranking)
    print("3 giá thấp nhất:", ranking[:3])
```

Kết quả hiển thị trên Console:

```plaintext
Giá theo thứ tự đăng bán: [259, 99, 149, 389, 129, 99, 459, 75]
Giá thấp đến cao: [459, 99, 99, 129, 149, 259, 389, 75]
3 giá thấp nhất: [459, 99, 99]
```

Đối chiếu với kết quả đúng: 459 (đắt nhất) lại lên đầu, 75 vẫn đứng cuối, ba giá "thấp nhất" sai. Các phần tử vẫn đủ (đổi chỗ đúng cách), nên lỗi nằm ở việc **chọn** phần tử để đổi.

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm của nhóm, hãy thực hiện:

**(1) Phân tích lỗi** (trả lời vào `PHAN_TICH.md`)

- Chạy tay mã hiện tại trên list giá của kịch bản: ghi `i`, các giá trị `j` được xét, `min_index` cuối lượt và list sau mỗi lượt (ít nhất ba lượt đầu).
- Dòng nào làm giá 75 không bao giờ được chọn? Vì sao lỗi này không lộ ra khi giá nhỏ nhất nằm ở giữa list?
- Dòng nào làm lượt sau có thể "kéo" một phần tử từ phần đã xếp trở lại phần chưa xếp? Chỉ ra lượt đầu tiên điều đó xảy ra trong kịch bản.
- Mỗi lỗi ứng với bước nào (B1 đến B5) của giải thuật bị cài sai?
- Sau khi sửa, lượt 1 và lượt 2 có `min_index` bằng bao nhiêu? Ở lượt nào phần tử đổi chỗ với chính nó?
- Với n sản phẩm, hàm đúng cần bao nhiêu lượt và bao nhiêu phép so sánh? Tính cho n = 8 và n = 2.000.
- Vì sao đoạn chạy thử chép list bằng `copy()` trước khi xếp? Nếu viết `ranking = prices` thì dòng in đầu tiên ra gì?
- Ghi bốn bộ dữ liệu thử: list rỗng; một phần tử; giá nhỏ nhất ở cuối; có giá trùng. Kèm kết quả mong đợi, tự chạy và ghi kết quả thật.

**(2) Sửa lỗi**

- Sửa `selection_sort` trong `loc_gia.py` đúng đặc tả. Không đổi tên hàm, tham số; không dùng `sort()`, `sorted()`.
- Không sửa đoạn chạy thử.
- Chạy `python loc_gia.py` phải in đúng phần "Kết quả đúng cần hiển thị" ở mục 1.
- Chạy `pytest -q` phải xanh cả 5 test.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex01`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-01 rồi chép các tệp vào kho: `loc_gia.py`, `test_loc_gia.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, sửa mã trong `loc_gia.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
