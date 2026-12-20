# Hợp nhất nhật ký giao dịch vé từ hai máy chủ của FUTA

### 1. Bối cảnh & Vấn đề

![Hai máy chủ ghi trùng phần lớn giao dịch; cuối ngày phải ghép thành một nhật ký đúng thứ tự, mỗi giao dịch một lần.](minh_hoa.png)

*Hai máy chủ ghi trùng phần lớn giao dịch; cuối ngày phải ghép thành một nhật ký đúng thứ tự, mỗi giao dịch một lần.*

Bạn là kỹ sư phần mềm trong nhóm đối soát của FUTA Bus Lines (xe Phương Trang).

Giao dịch vé (bán, hủy) được ghi ở **hai máy chủ** A và B để dự phòng. Mỗi máy chủ có nhật ký riêng, mỗi bản ghi là tuple `(thời điểm "HH:MM:SS", mã giao dịch, loại, mã vé)`, **đã xếp theo thời điểm**. Phần lớn giao dịch được ghi ở **cả hai** máy chủ (cùng mã giao dịch, cùng thời điểm), nhưng khi đường truyền chập chờn thì mỗi máy chủ có giao dịch mà máy kia thiếu. Cuối ngày, nhóm đối soát phải **hợp nhất** hai nhật ký thành một nhật ký duy nhất theo thời điểm, mỗi giao dịch đúng một lần, rồi tính số vé còn hiệu lực. Bản đối soát cũ chỉ nối hai nhật ký nên mỗi giao dịch bị đếm hai lần: doanh thu báo cáo gần gấp đôi thực thu, và kế toán mất cả buổi sáng để dò lại từng mã giao dịch. Một lỗi khác của bản cũ là coi mọi lệnh hủy đều hợp lệ, nên số vé còn hiệu lực có ngày ra số âm.

Một ngày cao điểm có hơn 100.000 bản ghi mỗi máy chủ. Nối hai nhật ký rồi xếp lại là bỏ phí thứ tự có sẵn; nhóm dùng **ý tưởng trộn** của Lesson 01, kết hợp `set` (Session 13) để nhận ra mã giao dịch đã gặp.

### 2. Yêu cầu nghiệp vụ

**2.1. `merge_logs(log_a, log_b)`**: trộn theo thời điểm; **cùng thời điểm thì bản ghi của A trước**; gặp mã giao dịch đã có thì bỏ. Trả `(list mới, số bản ghi bị bỏ)`.

**2.2. `valid_tickets(log)`**: duyệt nhật ký đã hợp nhất. `bán` thêm vé vào danh sách hiệu lực; `hủy` bỏ vé khỏi danh sách. Trả `(list vé còn hiệu lực theo thứ tự bán, list cảnh báo)`; cảnh báo theo thứ tự xuất hiện:

```plaintext
07:03:10 G05: vé V102 đã bán
07:05:30 G06: hủy vé V109 chưa bán
07:07:00 G07: loại giao dịch lạ đổi
```

**2.3. `report(log_a, log_b)`**: dòng tổng `Giao dịch: 7 | Bỏ trùng: 2 | Vé còn hiệu lực: 2`, rồi mỗi cảnh báo một dòng bắt đầu bằng `Cảnh báo `.

### 3. Edge Cases (Bẫy dữ liệu)

**Bẫy 1 — Bản trùng.** G01 và G04 có ở cả hai máy chủ: chỉ giữ một bản, đếm vào `Bỏ trùng`.

**Bẫy 2 — Cùng thời điểm, khác giao dịch.** G02 (máy chủ A) và G03 (máy chủ B) cùng 07:00:09: giữ cả hai, G02 trước.

**Bẫy 3 — Một máy chủ hết trước.** Phần còn lại của máy chủ kia vẫn phải qua bước bỏ trùng; một hoặc cả hai nhật ký rỗng không báo lỗi.

**Bẫy 4 — Giao dịch bất thường.** Bán lại vé đang hiệu lực, hủy vé chưa bán, loại giao dịch lạ: không đổi danh sách vé, chỉ thêm cảnh báo.

**Bẫy 5 — Không sửa dữ liệu, chạy nhanh.** Hai nhật ký giữ nguyên sau mọi lời gọi; hai nhật ký khoảng 48.000 bản ghi mỗi bên, `merge_logs` xong trong 2 giây.

**Kịch bản chạy thử.** Chạy `python nhat_ky_ve.py` (đoạn chạy thử có sẵn ở cuối tệp) phải in ra đúng:

```plaintext
Thứ tự: G01, G02, G03, G04, G05, G06, G07 | bỏ 2
Giao dịch: 7 | Bỏ trùng: 2 | Vé còn hiệu lực: 2
Cảnh báo 07:03:10 G05: vé V102 đã bán
Cảnh báo 07:05:30 G06: hủy vé V109 chưa bán
Cảnh báo 07:07:00 G07: loại giao dịch lạ đổi
['Giao dịch: 0 | Bỏ trùng: 0 | Vé còn hiệu lực: 0']
```

### 4. Yêu cầu

Với vai trò kỹ sư phần mềm, bạn phải thực hiện đầy đủ hai phần sau:

**(1) Phân tích và thiết kế giải pháp (bắt buộc, viết vào `PHAN_TICH.md`)**

- Phân tích Input/Output: với từng hàm, nêu dữ liệu đầu vào (kiểu dữ liệu) và giá trị trả về trong trường hợp thường và trong từng bẫy.
- Giải thuật `merge_logs` từng bước (B1, B2, …) và lưu đồ; nêu cách bỏ trùng và vì sao không thể chỉ so bản ghi vừa lấy với bản ghi đứng ngay trước nó.
- Chạy tay `merge_logs` trên kịch bản: ghi `i`, `j`, bản ghi được lấy, giữ hay bỏ.
- Bộ dữ liệu thử: lập bảng ít nhất 6 đầu vào phủ đủ 5 bẫy ở mục 3, mỗi dòng ghi kết quả mong đợi (tính tay trước khi chạy) và kết quả chạy thật.
- Độ phức tạp thời gian và bộ nhớ phụ của `merge_logs` theo n, m bản ghi; so với cách nối hai nhật ký rồi gọi `sorted`. Độ phức tạp của `valid_tickets` với cách lưu vé hiệu lực bạn chọn, và cách cải thiện nếu cần.

**(2) Triển khai code**

- Viết thân các hàm còn trống trong `nhat_ky_ve.py`. Không đổi tên, tham số, thông báo.
- `merge_logs` không dùng `sort()`, `sorted()`; không sửa hai nhật ký vào.
- Xử lý đủ 5 bẫy ở mục 3; `python nhat_ky_ve.py` in đúng kịch bản chạy thử; `pytest -q` xanh cả 5 test có sẵn.
- Mã sạch, dễ đọc, tên biến theo snake_case, có chú thích ở điều kiện chọn bên và chỗ bỏ trùng.

### 5. Quy định nộp bài

1. Tạo một kho GitHub riêng cho bài này, đặt tên theo mẫu `[Tên Lớp]_IT301_Session17_Ex12`.
2. Tải thư mục khởi đầu tại https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-17-merge-sort-va-sap-xep-trong-python/bai-12 rồi chép các tệp vào kho: `nhat_ky_ve.py`, `test_nhat_ky_ve.py`, `PHAN_TICH.md`.
3. Điền phần phân tích vào `PHAN_TICH.md`, viết mã trong `nhat_ky_ve.py`.
4. Mức AI của bài: AI-0 (tự làm, không dùng AI).
5. Đưa bài làm lên kho và nộp đường dẫn kho lên hệ thống.
