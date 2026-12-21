Input/Output từng chức năng

Chức năng	Input	Output (thường)	Bẫy
1. Tìm chuyến	điểm đi, điểm đến	Còn chỗ: VX101 (4 chỗ), VX104 (12 chỗ)	chuyến hết chỗ hoặc chiều ngược không hiện; không có chuyến → Không có chuyến còn chỗ từ <đi> đến <đến>
2. Giữ chỗ	mã chuyến, số vé	Đã giữ chỗ trên VX101. Còn 2 chỗ.	số vé ngoài 1–5 hoặc không phải số → Số vé phải từ 1 đến 5; quá số chỗ → Chuyến <MÃ> chỉ còn <n> chỗ; mã sai → Không có chuyến <MÃ>; lỗi không đổi dữ liệu
3. Chọn giải pháp	1 hoặc 2	Đang dùng giải pháp <n>.	chuyến và số chỗ giữ nguyên khi đổi
4. Đo	n = 2.000, 4.000, 8.000	bảng n | ms giải pháp 1 | ms giải pháp 2	không
5. Thoát	không	thông báo tạm biệt	không

Luồng chương trình

Tạo station = make_station(SearchV1).
Lặp: in menu, đọc lựa chọn.
Chọn 1: đọc điểm đi và điểm đến, in find_message.
Chọn 2: đọc mã và số vé, gọi book_ticket. Hợp lệ thì in số chỗ còn lại, không thì in lỗi.
Chọn 3: menu phụ, gọi switch với lớp tương ứng.
Chọn 4: gọi benchmark và in bảng.
Chọn 5: thoát vòng lặp.

Hai giải pháp

Giải pháp 1 giữ một list chuyến. Dữ liệu sau make_station: [["VX101","hà nội","sa pa",4], ["VX102","hà nội","hải phòng",9], ...]. Tìm và giữ chỗ đều duyệt list.
Giải pháp 2 thêm hai index: dict mã → bản ghi, và dict tuyến → danh sách bản ghi cùng tuyến giữ thứ tự chuyến. Với tuyến Hà Nội → Sa Pa, dict chỉ có [VX101, VX103, VX104].

Mã giả:

Giải pháp 1:
  find(đi, đến): với mỗi chuyến theo thứ tự, nếu đúng tuyến và còn chỗ thì thêm vào kết quả
  book(mã, n): với mỗi chuyến, nếu đúng mã thì trừ chỗ và trả về

Giải pháp 2:
  find(đi, đến): lấy danh sách của tuyến từ dict, lọc chuyến còn chỗ
  book(mã, n): tra dict theo mã, trừ chỗ

Số chuyến bị duyệt (quầy mẫu, 6 chuyến; tuyến Hà Nội → Sa Pa có 3 chuyến)

Thao tác	Giải pháp 1	Giải pháp 2
Tìm	6 (duyệt tất cả)	3 (chỉ chuyến cùng tuyến)
Giữ chỗ	tới 6 (trung bình khoảng một nửa)	0 (tra dict)

Big-O (N là số chuyến, r là số chuyến cùng tuyến)

Thao tác	Giải pháp 1	Giải pháp 2
find	O(N)	O(r)
book	O(N)	O(1) trung bình
Bộ nhớ thêm	không	O(N) cho hai dict

So sánh 5 tiêu chí

Các số đo dưới đây là số đo mẫu lấy từ đề (máy soạn đề, Python 3.13). Bạn cần chạy chức năng 4 trên máy mình và thay vào.

Tiêu chí	Giải pháp 1	Giải pháp 2
Tốc độ (n=8000, mẫu của đề)	3208.4 ms	28.4 ms
Bộ nhớ	thấp nhất, chỉ một list	cao hơn một chút vì hai dict
Độ dễ đọc	rất dễ, một vòng lặp	hơi nhiều hơn, cần hiểu index
Dễ bảo trì	dễ, nhưng mỗi thay đổi phải nhớ duyệt	phải giữ index đồng bộ khi thêm chuyến
Phù hợp bối cảnh	chỉ phù hợp vài chục chuyến	phù hợp hàng chục nghìn chuyến và dịp lễ

Chọn giải pháp 2. Đề yêu cầu giải pháp 2 không duyệt mọi chuyến ở mỗi lần tìm hay giữ chỗ. Thời gian của giải pháp 1 tăng gần bậc hai theo n (từ 185 ms lên 3208 ms khi n tăng bốn lần), còn giải pháp 2 tăng gần tuyến tính. Đổi lại, giải pháp 2 tốn thêm bộ nhớ cho hai index và phải giữ hai index đồng bộ khi số chỗ thay đổi. Vì bản ghi dùng chung giữa list, dict mã và dict tuyến, một lần trừ chỗ tự phản ánh ở cả ba.