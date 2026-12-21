3. PHAN_TICH.md (phần chính)

Input/Output từng chức năng

Chức năng	Input	Output (thường)	Bẫy
1. Quét vé	mã vé	Mời vào, ghế <ghế>.	đã quét → Vé <MÃ> đã quét, ghế <ghế>; vé lạ hoặc đã hoàn → Vé không thuộc suất chiếu này: <MÃ>; không đổi scanned
2. Hoàn vé	mã vé	Đã hoàn vé, ghế <ghế> được mở bán lại.	đã quét → Vé đã quét, không hoàn được; vé lạ hoặc đã hoàn → Vé không thuộc suất chiếu này; không đổi show hay scanned
3. Thống kê	lựa chọn 1 hoặc 2	Đã vào k/n khách, hoặc Chưa vào: LT.. (ghế), ...	sau khi hoàn, n giảm; tất cả đã vào → Chưa vào: không có
4. Thoát	không	Đã vào k/n khách. Đóng cửa phòng chiếu!	không

Luồng chương trình

Tạo show = make_show() và scanned = set().
Lặp: in menu, đọc lựa chọn.
Chọn 1: đọc mã, gọi scan. Hợp lệ thì in ghế, không thì in lỗi.
Chọn 2: đọc mã, gọi refund. Hợp lệ thì xóa vé khỏi show và in ghế được mở lại.
Chọn 3: vào menu phụ, gọi arrived_line hoặc not_arrived.
Chọn 4: in số khách đã vào và thoát vòng lặp.

Vì sao vé đã quét là set, còn vé của suất là dict

Vé của suất cần tra ghế theo mã và giữ thứ tự bán, nên dict {mã: ghế} là phù hợp. Python 3.7+ giữ thứ tự chèn.
Vé đã quét chỉ cần một câu hỏi: "mã này đã vào chưa?". Set trả lời câu này trong O(1) và không cần lưu ghế. Ghế được lấy từ dict khi cần.
Nếu dùng list cho vé đã quét, mỗi lần kiểm tra phải duyệt cả danh sách, tức O(k) với k là số vé đã quét. Với 50.000 vé quét, tổng chi phí tăng bậc hai.

Big-O (N là số vé trong suất, k là số vé đã quét)

Thao tác	Big-O	Lý do
scan	O(1) trung bình	một lần tra dict, một lần tra set, một lần thêm vào set
refund	O(1) trung bình	tra set, tra dict, xóa khỏi dict
arrived_line	O(1)	len() của dict và set
not_arrived	O(N)	phải duyệt mọi vé để liệt kê những vé chưa vào

Bảng scanned và số vé trong suất sau từng thao tác (màn hình mẫu)

Bước	Thao tác	Kết quả	scanned sau bước	Số vé trong suất
1	quét LT1001	Mời vào, ghế F07	{LT1001}	8
2	quét lt1001	Lỗi: đã quét, ghế F07	{LT1001}	8
3	quét LT2001	Lỗi: không thuộc suất	{LT1001}	8
4	quét lt1003	Mời vào, ghế G01	{LT1001, LT1003}	8
5	hoàn LT1005	Đã hoàn, ghế H10	{LT1001, LT1003}	7
6	hoàn LT1003	Lỗi: đã quét, không hoàn được	{LT1001, LT1003}	7
7	thống kê 1	Đã vào 2/7 khách	{LT1001, LT1003}	7
8	thống kê 2	Chưa vào: LT1002 (F08), LT1004 (G02), LT1006 (H11), LT1007 (A01), LT1008 (A02)	{LT1001, LT1003}	7
9	quét LT1005	Lỗi: không thuộc suất	{LT1001, LT1003}	7
10	thoát	Đã vào 2/7 khách. Đóng cửa phòng chiếu!	{LT1001, LT1003}	7