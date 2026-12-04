# Phân tích và Thiết kế: ZaloPay Wallet History CLI

## 1. Input / Output & Xử lý ngoại lệ (Edge Cases)

* **Chức năng 1 — Xem số dư và khoản chi lớn nhất:**
  * *Input:* Danh sách giao dịch `txs` (mỗi phần tử dạng `[mã, loại, số_tiền]`).
  * *Output (Thường):*
    * Nếu số giao dịch $\le 500$ (`RECURSION_SAFE`): Tính bằng đệ quy (`net_rec`), in `Số dư: <tiền> (tính bằng đệ quy, <n> giao dịch)`. Sau đó tìm khoản chi lớn nhất bằng đệ quy (`largest_spend`): nếu có khoản chi, in `Khoản chi lớn nhất: <mã> <tiền>`; nếu không có khoản chi nào (`None`), in `Chưa có khoản chi nào.`.
    * Nếu số giao dịch $> 500$: Tính bằng vòng lặp (`net_loop`), in `Số dư: <tiền> (tính bằng vòng lặp, <n> giao dịch)` và không gọi hàm tìm khoản chi lớn nhất đệ quy.
  * *Bẫy 1 (Lịch sử dài 100.000 giao dịch):* Tự động chuyển sang `net_loop`, tính toán trong vài mili-giây ($< 2$ giây) và không ném `RecursionError`.
  * *Bẫy 3 (Không có khoản chi):* `largest_spend` trả về `None`; nếu có hai khoản chi bằng nhau thì giữ khoản đứng trước.

* **Chức năng 2 — Nạp hoặc chi:**
  * *Input:* Chuỗi loại giao dịch (`NAP` hoặc `CHI`, không phân biệt hoa thường) và số tiền nguyên dương.
  * *Output (Thường):* Tự sinh mã tiếp theo (`ZP007`, `ZP008`, ...), thêm giao dịch vào `txs`, tính lại số dư và in `Đã ghi <mã>. Số dư: <tiền>`.
  * *Bẫy 4 (Dữ liệu sai / Chi vượt số dư):*
    * Loại giao dịch khác `NAP`/`CHI` -> In `Lỗi: Loại giao dịch phải là NAP hoặc CHI`.
    * Số tiền không phải số nguyên dương ($\le 0$) -> In `Lỗi: Số tiền phải là số nguyên dương`.
    * Chi vượt quá số dư hiện tại (`amount > current_bal`) -> In `Lỗi: Số dư không đủ: còn <số_dư_hiện_tại>`. Chi đúng bằng số dư (`amount == current_bal`) thì hợp lệ.

* **Chức năng 3 — Nạp lịch sử dài (giả lập):**
  * *Input:* Danh sách giao dịch hiện tại `txs`.
  * *Output:* Bổ sung thêm 20.000 giao dịch giả lập từ `make_big_txs(20000)` vào `txs` và in xác nhận tổng số giao dịch hiện có.

* **Chức năng 4 — Đo đệ quy và vòng lặp:**
  * *Input:* Các mốc kích thước $n \in \{200, 400, 800\}$ và $n = 5000$.
  * *Output:* In bảng thời gian chạy (ms) bằng `timeit` giữa `net_rec` và `net_loop`, sau đó kiểm tra `recursion_fails(5000)` và in `Đệ quy với 5000 giao dịch: gặp RecursionError`.

* **Chức năng 5 & Menu chính:**
  * *Chọn 5:* In `Cảm ơn quý khách. Hẹn gặp lại!` và thoát chương trình.
  * *Bẫy 5 (Menu sai):* Nhập ngoài `1` đến `5` -> In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

---

## 2. Phân tích Call Stack & Độ phức tạp đệ quy

### a. Sơ đồ Call Stack của `net_rec` với 3 giao dịch
Giả sử `txs = [["ZP001", "NAP", 500000], ["ZP002", "CHI", 45000], ["ZP003", "CHI", 120000]]`:

```text
[Khung 4] net_rec(txs, 3)  --> base case (i == 3) trả về 0
[Khung 3] net_rec(txs, 2)  --> chờ kết quả khung 4, tính -120000 + 0 = -120000
[Khung 2] net_rec(txs, 1)  --> chờ kết quả khung 3, tính -45000 + (-120000) = -165000
[Khung 1] net_rec(txs, 0)  --> chờ kết quả khung 2, tính +500000 + (-165000) = 335000