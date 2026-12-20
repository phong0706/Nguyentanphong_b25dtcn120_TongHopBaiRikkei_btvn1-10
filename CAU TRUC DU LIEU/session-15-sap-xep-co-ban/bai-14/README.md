# Báo giá bị nhập trùng khi người bán đăng hàng theo lô trên Lazada

### 1. Bối cảnh & Vấn đề

![Người bán tải lên cả lô hàng; công cụ phải chỉ ra những giá bị chép trùng trước khi đăng.](minh_hoa.png)

*Người bán tải lên cả lô hàng; công cụ phải chỉ ra những giá bị chép trùng trước khi đăng.*

Bạn là kỹ sư phần mềm trong nhóm công cụ người bán của Lazada.

Người bán thường đăng hàng theo **lô**: tải lên một tệp nhiều món, mỗi dòng một giá (nghìn đồng). Khi một giá xuất hiện nhiều lần trong lô, rất có thể người bán đã chép nhầm một dòng; công cụ phải báo các giá bị trùng để người bán kiểm tra lại trước khi đăng. Phần lớn lô hàng được xuất từ phần mềm bán hàng của shop nên **đã xếp theo giá**; một số lô được nhập tay nên lộn xộn.

Công cụ chạy ngay trên trình tải lên: người bán bấm "Kiểm tra lô" và chờ kết quả, nên báo cáo phải có gần như tức thì, kể cả với lô vài nghìn món. Báo sót một giá trùng thì khách có thể thấy hai món giống hệt nhau với hai mã khác nhau; báo thừa thì người bán mất thời gian rà lại cả lô.

Ví dụ lô `[149, 99, 259, 99, 389, 149, 75, 99, 459]`: giá 99 xuất hiện ba lần, 149 hai lần; báo cáo là `Giá bị trùng: 99, 149` (tăng dần, mỗi giá một lần).

Nhóm cần **hai giải pháp khác nhau**, so sánh, rồi chọn một giải pháp cho báo cáo. Chỉ dùng kiến thức đã học trong môn đến buổi này; không dùng `sort()`, `sorted()`, `set`, `dict`, `count()`, `collections`.

### 2. Yêu cầu nghiệp vụ

**2.1. `duplicated_prices_v1(prices)` và `duplicated_prices_v2(prices)`**: trả về list **tăng dần** các giá xuất hiện từ 2 lần trở lên, mỗi giá **một lần**. Hai hàm cho cùng kết quả trên mọi đầu vào nhưng khác nhau về cách làm; cả hai **không sửa** `prices`.

**2.2. `report(prices)`**: dòng báo cáo dùng giải pháp bạn chọn:

```plaintext
Giá bị trùng: 99, 149
Không có giá trùng
```

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Trùng nhiều lần.** Giá 99 xuất hiện ba lần chỉ được báo **một** lần; `[7, 7, 7, 7]` cho `[7]`.

**Bẫy 2 — Không có trùng.** Lô rỗng, lô một món, lô không có giá trùng: `[]` và `Không có giá trùng`.

**Bẫy 3 — Thứ tự kết quả.** Kết quả luôn tăng dần, dù giá trùng xuất hiện theo thứ tự nào trong lô: lô `[149, 99, 149, 99]` và lô `[99, 149, 99, 149]` đều cho `[99, 149]`.

**Bẫy 4 — Không sửa lô.** Sau khi gọi, lô giữ nguyên thứ tự (người bán còn sửa tiếp trên lô này).

**Bẫy 5 — Lô lớn đã xếp.** Lô 2.001 món đã xếp theo giá (chỉ trùng ở cuối), `report` gọi 50 lần phải xong trong **1 giây**. Hãy đo để biết giải pháp nào đạt, và vì sao loại dữ liệu ảnh hưởng tới lựa chọn.

**Kịch bản chạy thử.** Chạy `python gia_trung.py` phải in ra đúng (dòng đầu in thêm kết quả của hai giải pháp để đối chiếu):

```plaintext
Giá bị trùng: 99, 149 | [99, 149] [99, 149]
Không có giá trùng
Không có giá trùng
Lô gốc: [149, 99, 259, 99, 389, 149, 75, 99, 459]
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ ba phần sau:

**(1) Đề xuất và phân tích nhiều giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output của ba hàm: kiểu dữ liệu đầu vào, giá trị trả về trong trường hợp thường và trong từng bẫy.
- Đề xuất **ít nhất hai giải pháp** khác nhau. Với mỗi giải pháp: mô tả ý tưởng trong 2–3 câu, minh họa trên ví dụ ở mục 1, viết giải thuật từng bước (B1, B2, …) và vẽ lưu đồ.
- Đếm số phép so sánh của hai giải pháp trên ba loại lô: đã xếp, xáo trộn, xếp ngược, với n = 500, 1.000, 2.000 (hạt giống cố định). Đo thêm thời gian bằng `timeit`; ghi phiên bản Python và máy đo. Khi n gấp đôi, số đếm gấp mấy lần?
- So sánh theo bảng 5 tiêu chí: thời gian (Big-O, tốt nhất và xấu nhất), bộ nhớ phụ (Big-O), kết quả đo, độ dễ đọc và dễ bảo trì, mức phù hợp với bối cảnh (phần lớn lô đã xếp).
- Chọn giải pháp cho `report` và nêu lý do dựa trên bảng so sánh. Lựa chọn không có lý do không được tính điểm.

**(2) Chạy tay**

- Với mỗi giải pháp, chạy tay ví dụ ở mục 1: ghi dữ liệu trung gian (list kết quả, hoặc bản chép sau khi xếp) và số phép so sánh.

**(3) Triển khai code**

- Viết thân các hàm trong `gia_trung.py`. Không đổi tên hàm, tham số, thông báo.
- Hai hàm `_v1`, `_v2` cho cùng kết quả nhưng khác nhau về cách làm; `report` dùng giải pháp đã chọn.
- Không dùng `sort()`, `sorted()`, `set`, `dict`, `count()`, `collections`.
- Xử lý đủ 5 bẫy; `python gia_trung.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 8 test có sẵn (các test về giải pháp chạy trên cả hai hàm).
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích nêu ý tưởng và độ phức tạp ở đầu mỗi hàm.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session15_Ex14`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-15-sap-xep-co-ban/bai-14 rồi chép các tệp vào kho: `gia_trung.py`, `test_gia_trung.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `gia_trung.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
