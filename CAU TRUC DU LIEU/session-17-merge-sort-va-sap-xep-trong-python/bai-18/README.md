# Sổ lên xe điện tử từ nhiều máy quét vé của FUTA

### 1. Bối cảnh & Vấn đề

![Nhiều máy quét gửi bản ghi cùng lúc; sổ lên xe phải ra đúng thứ tự, phát hiện quét lặp và khách lên nhầm xe.](minh_hoa.png)

*Nhiều máy quét gửi bản ghi cùng lúc; sổ lên xe phải ra đúng thứ tự, phát hiện quét lặp và khách lên nhầm xe.*

Bạn là kỹ sư phần mềm trong nhóm vận hành bến của FUTA Bus Lines (xe Phương Trang), phụ trách trọn tính năng **sổ lên xe điện tử**.

Trước giờ chạy, khách lên xe bằng cách quét mã vé. Mỗi xe có nhiều **máy quét**: cửa trước, cửa sau, máy cầm tay của phụ xe; trạm lớn có hàng chục máy quét cho các xe chạy cùng giờ. Mỗi máy gửi list bản ghi `(thời điểm "HH:MM:SS", mã vé)`, **đã xếp theo thời điểm**. Danh sách `sources` có thứ tự cố định: **cùng thời điểm thì bản ghi của máy đứng trước trong `sources` tính trước**. `manifest` là list mã vé đã bán cho chuyến, theo thứ tự bán.

Sổ lên xe cần: ai đã lên xe theo đúng thứ tự quét, ai chưa lên, bao nhiêu lần một vé bị quét lại (khách bấm nhầm, hoặc đưa vé cho người khác), và vé nào không thuộc chuyến (khách lên nhầm xe). Hàm `merge_two` (có sẵn) trộn hai list bản ghi.

### 2. Yêu cầu nghiệp vụ

**2.1. `merge_scans(sources)`**: trộn mọi máy thành **list mới** theo thời điểm, đúng quy định cùng thời điểm; không sửa `sources`.

**2.2. `boarding_report(sources, manifest)`**: duyệt bản ghi đã trộn. Vé thuộc chuyến quét **lần đầu** là lên xe; quét lại tính vào quét lặp; vé ngoài `manifest` là vé không thuộc chuyến (mỗi mã ghi một lần, theo thứ tự gặp). Trả các dòng theo thứ tự sau, dòng nào không có nội dung thì **bỏ** (trừ dòng đầu):

```plaintext
Lên xe: 5/6
Thứ tự lên xe: V101, V102, V104, V103, V105
Chưa lên xe: V106
Quét lặp: 1 lần
Vé không thuộc chuyến: V909
```

`Chưa lên xe` liệt kê theo thứ tự trong `manifest`.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Cùng thời điểm ở nhiều máy.** V101 (cửa trước) và V102 (cửa sau) cùng 21:40:05: V101 trước. V104 và V103 cùng 21:41:10: V104 trước vì cửa trước đứng trước máy phụ xe.

**Bẫy 2 — Quét lặp.** V101 quét lại lúc 21:44:00: không đổi thứ tự lên xe, chỉ tăng `Quét lặp`.

**Bẫy 3 — Vé lạ.** V909 không có trong `manifest`: không tính lên xe, ghi một lần dù quét nhiều lần.

**Bẫy 4 — Không máy, máy rỗng, chuyến rỗng.** `sources = []` hoặc mọi máy rỗng: không báo lỗi; chuyến không bán vé nào chỉ có dòng `Lên xe: 0/0`.

**Bẫy 5 — Trạm lớn.** 64 máy quét × 3.000 bản ghi, `manifest` 100.000 vé: `boarding_report` xong trong **2 giây**.

**Kịch bản chạy thử.** Chạy `python so_len_xe.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Lên xe: 5/6
Thứ tự lên xe: V101, V102, V104, V103, V105
Chưa lên xe: V106
Quét lặp: 1 lần
Vé không thuộc chuyến: V909
['Lên xe: 0/1', 'Chưa lên xe: V201'] ['Lên xe: 0/0']
```

### 4. Yêu cầu

Bạn phụ trách trọn tính năng và phải thực hiện đủ ba phần:

**(1) Phân tích và thiết kế (viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của hai hàm, trong trường hợp thường và trong từng bẫy.
- Thiết kế `merge_scans`: cách trộn k máy, giải thích vì sao giữ đúng quy định cùng thời điểm; so số phần tử được chép với cách trộn lần lượt từng máy vào kết quả (công thức theo N bản ghi, k máy).
- Thiết kế `boarding_report`: dùng cấu trúc nào để biết một vé đã bán, đã lên xe (Session 13); giải thuật từng bước và lưu đồ.
- Chạy tay kịch bản: bản ghi sau khi trộn, rồi trạng thái sau từng bản ghi.
- Bộ dữ liệu thử: bảng ít nhất 6 đầu vào phủ đủ 5 bẫy, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp thời gian và bộ nhớ phụ của hai hàm theo N bản ghi, k máy, m vé đã bán.

**(2) Triển khai code**

- Viết thân các hàm trong `so_len_xe.py`. Không đổi tên, tham số, thông báo; giữ nguyên `merge_two`; được thêm hàm phụ.
- Không dùng `sort()`, `sorted()`; không sửa `sources`, `manifest`.
- Xử lý đủ 5 bẫy; `python so_len_xe.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở chỗ quyết định thứ tự và độ phức tạp.

**(3) Nghiên cứu mở rộng (viết vào mục cuối của `PHAN_TICH.md`, mức AI-1)**

- Tìm hiểu `heapq.merge` trong thư viện chuẩn Python: nó trộn k list đã xếp thế nào (ý tưởng của cấu trúc heap), có giữ thứ tự nguồn khi khóa bằng nhau không, và vì sao nó trả về một iterator thay vì list.
- Tạo `nghien_cuu.py`: dùng `heapq.merge(..., key=...)` thay cho `merge_scans`, kiểm tra cùng kết quả trên dữ liệu của bẫy 5; đo hai cách bằng `timeit`; đo thêm thời gian khi chỉ cần 10 bản ghi đầu tiên.
- Kết luận gửi nhóm: khi nào dùng hàm tự viết, khi nào dùng `heapq.merge`. Ghi nguồn đã đọc.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex18`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-18 rồi chép các tệp vào kho: `so_len_xe.py`, `test_so_len_xe.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `so_len_xe.py`, tạo `nghien_cuu.py` cho phần nghiên cứu.
4. Mức AI của bài: AI-0 cho phần (1), (2); AI-1 cho phần nghiên cứu (được hỏi AI để tìm tài liệu, mọi số đo phải tự chạy).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
