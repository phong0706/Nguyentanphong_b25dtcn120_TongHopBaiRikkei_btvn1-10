Input/Output từng chức năng

Chức năng	Input	Output (thường)	Bẫy
1. Xem thực đơn	không	5 dòng mã | tên | giá	không
2. Bán món	mã món, số ly	Đã bán <tên>. Trong ca: N ly	mã sai → Không có món <MÃ>; số ly sai → Số ly phải từ 1 đến 20; sai thì không đổi sales
3. Thống kê ca	sales	một dòng mỗi món theo thứ tự thực đơn, dòng Tổng doanh thu	ca trống → chỉ Tổng doanh thu: 0đ
4. Bán chạy nhất	sales	Bán chạy nhất: A, B (N ly)	ca trống → Lỗi: Ca này chưa bán món nào
5. Thoát	không	thông báo tạm biệt, kết thúc	không

Luồng chương trình

Tạo menu và sales = {}.
Lặp: in menu, đọc lựa chọn.
Chọn 2: đọc mã và số ly → sell. Nếu hợp lệ thì tăng sales[mã], nếu không thì in lỗi và không đổi gì.
Chọn 3 và 4: gọi hàm thống kê hoặc bán chạy, in kết quả hoặc lỗi.
Chọn 5: thoát vòng lặp.

Chạy tay sales theo màn hình mẫu

Bán td02 3 ly: sales = {"TD02": 3}. Chuẩn hóa mã thành TD02, cộng dồn vào khóa đó.
Bán XX99 1 ly: lỗi Không có món XX99, sales vẫn là {"TD02": 3}.

So sánh Big-O, với N là số lần bán trong ca và M là số món (M = 5)

	Cách cũ (list + đếm lại cuối ca)	Cách mới (dict đếm ngay)
Ghi một lần bán	O(1), append vào list	O(1) trung bình, cộng vào dict
Thống kê cuối ca	O(N·M) nếu đếm lại cho từng món bằng vòng lặp lồng nhau	O(M) vì chỉ duyệt thực đơn
Ví dụ 100.000 lần bán	phải duyệt 100.000 phần tử cho mỗi món khi thống kê	100.000 lần cộng O(1), thống kê chỉ 5 bước