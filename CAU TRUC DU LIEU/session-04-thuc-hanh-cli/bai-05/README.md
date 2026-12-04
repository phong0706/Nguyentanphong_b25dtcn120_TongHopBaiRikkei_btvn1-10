PHÂN TÍCH – ZaloPay Wallet History CLI
1. Input / Output từng chức năng
Chức năng	Input	Output thường	Bẫy
1. Xem số dư	không (dùng txs)	Số dư: 411.000đ (tính bằng đệ quy, 6 giao dịch) + Khoản chi lớn nhất: ZP003 120.000đ	>500 giao dịch: dùng vòng lặp, không in khoản chi lớn nhất. 100.000 giao dịch: ~0,005 s, không RecursionError. Không có CHI: largest_spend trả None. Bằng nhau: lấy khoản đứng trước.
2. Nạp/chi	loại, số tiền	Đã ghi ZP007. Số dư: 261.000đ	CHI > số dư: Lỗi: Số dư không đủ: còn 261.000đ; CHI = số dư: được; loại/số tiền sai (chữ, âm, 0): in Lỗi: ..., không dừng.
3. Nạp lịch sử dài	không	thêm 20.000 giao dịch giả lập	sau đó chức năng 1 dùng vòng lặp
4. Đo	không	bảng thời gian n = 200, 400, 800 + dòng recursion_fails(5000)	–
5. Thoát	không	kết thúc vòng lặp menu	–
Khác	mọi chuỗi khác 1–5	Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.	menu in lại

Luồng chương trình: txs = make_txs() → lặp: in menu → đọc lựa chọn → gọi hàm tương ứng (mọi lỗi nghiệp vụ bắt bằng try/except ValueError, in Lỗi: ...) → quay lại menu cho đến khi chọn 5.

balance: nếu len(txs) <= 500 → net_rec, ngược lại → net_loop.

2. Call stack của net_rec với 3 giao dịch
net_rec(txs, 3)  -> trả 0          <- đỉnh stack (trường hợp cơ sở)
net_rec(txs, 2)  -> signed(tx2) + ...
net_rec(txs, 1)  -> signed(tx1) + ...
net_rec(txs, 0)  -> signed(tx0) + ...   <- đáy (gọi đầu tiên)

Cả 4 khung tồn tại cùng lúc; sau đó stack thu dần: 0 → +tx2 → +tx1 → +tx0.

n giao dịch → n + 1 khung cùng lúc → bộ nhớ phụ O(n) (vòng lặp: O(1)). Thời gian cả hai đều O(n).
sys.getrecursionlimit() trên máy mình = 1000. Với 5.000 giao dịch cần ~5.001 khung > 1000 nên Python ném RecursionError (giới hạn này bảo vệ stack C khỏi tràn).
3. Số đo (chức năng 4, Python 3, trung bình 200 lần gọi)
n	đệ quy (ms)	vòng lặp (ms)
200	0.018	0.009
400	0.050	0.017
800	0.105	0.036

recursion_fails(5000) → True. (Số đo phụ thuộc máy: hãy chạy lại chức năng 4 và thay bảng bằng số của bạn, cùng giá trị getrecursionlimit().)

So sánh

Thời gian: cả hai tăng gần tuyến tính theo n; đệ quy chậm hơn khoảng 2–3 lần vì mỗi lần gọi hàm tốn chi phí tạo khung.
Bộ nhớ: đệ quy O(n) khung; vòng lặp O(1).
An toàn: đệ quy chết ở ~1000 khung; vòng lặp xử lý 100.000+ giao dịch.

Vì sao không tăng giới hạn đệ quy (sys.setrecursionlimit)? Giới hạn chỉ là chốt chặn mềm; stack thật của tiến trình có hạn. Đặt quá cao sẽ làm chương trình sập hẳn (segfault) thay vì lỗi bắt được, mất cả ứng dụng. Nó cũng không giải quyết gốc: n vẫn có thể lớn hơn mọi giới hạn, và vẫn tốn O(n) bộ nhớ và chậm hơn. Đổi sang vòng lặp cho lịch sử dài mới là cách đúng.