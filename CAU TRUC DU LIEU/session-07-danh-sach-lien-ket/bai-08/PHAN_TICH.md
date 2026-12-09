Câu 1. Sau play_first() và next_song(), current ở node ZM002. Lệnh prev_song() của mã cũ gán current = current.next, tức là đi theo next tới ZM003. Đây là sai chiều. Phải sửa dòng gán thành self.current = self.current.prev.

Câu 2. Ở lần bấm "Bài trước" thứ hai, current đang ở ZM003. ZM003.next là None, nên sau lệnh gán current thành None. Dòng return sau đó thực hiện None.value, nên Python báo AttributeError: 'NoneType' object has no attribute 'value'.

Câu 3. Sau lỗi đó, trình phát không còn biết bài đang phát là bài nào. current đã là None và không còn tham chiếu nào tới ZM003. Phải kiểm tra biên trước khi dời vì một khi gán current = None thì thông tin về vị trí hiện tại đã mất. Nếu kiểm tra trước, khi không dời được thì current vẫn giữ nguyên node cũ và trình phát vẫn biết mình đang ở đâu.

Câu 4. Điều kiện chỉ dùng current:

Đang ở bài cuối: current.next is None
Đang ở bài đầu: current.prev is None

Câu 5. Với trình phát mới mở, current là None. Lệnh next_song() của mã cũ báo AttributeError: 'NoneType' object has no attribute 'next' ở dòng self.current = self.current.next, vì nó truy cập .next của None.

Câu 6. Khi danh sách rỗng, head là None. Mã cũ gán current = None rồi truy cập self.current.value, nên lỗi AttributeError. Cách sửa là kiểm tra self.head is None trước và trả về Danh sách phát đang trống. mà không đụng tới current.

Câu 7. Với danh sách liên kết đôi, mỗi lần bấm nút chỉ cần đi một bước qua next hoặc prev, nên số bước là hằng số, không phụ thuộc số bài. Với 3 bài hay 3.000 bài, số bước vẫn như nhau.

Với danh sách liên kết đơn, mỗi node chỉ có next. Để lùi một bài, phải bắt đầu từ head rồi đi tới node đứng ngay trước current. Nếu danh sách có n bài, nút "Bài trước" có thể tốn tới khoảng n − 1 bước, nên độ phức tạp là O(n). Đây là lý do danh sách phát cần liên kết đôi.