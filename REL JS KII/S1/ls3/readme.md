Lựa chọn: Hướng tiếp cận 2 - Chuỗi cờ hiệu Boolean phân tầng (Tiered Boolean Flags).

Lý do lựa chọn:

Đơn giản hóa logic kinh doanh: Bằng cách chia nhỏ các quy tắc nghiệp vụ thành các cờ hiệu (isGiam20kValid, isFreeshipValid), mã nguồn trở nên rõ ràng, dễ viết unit test và hạn chế tối đa sai sót logic.

Loại trừ lẫn nhau an toàn mà không dùng structural branching: Việc sử dụng logic loại trừ (ví dụ: cờ thứ hai phụ thuộc vào cờ thứ nhất dạng !isGiam20kValid && ...) đảm bảo nguyên tắc nghiệp vụ chỉ có tối đa 1 ưu đãi được áp dụng mà không cần tới câu lệnh if-else hay toán tử ba ngôi ? :.

Tính bao đóng dữ liệu: Ép giá trị logic thành kiểu số (Number(boolean)) để thực hiện phép nhân số học giúp kết hợp mượt mà giữa logic kiểm định và phép tính tài chính.

3. Phân tích chi tiết rủi ro gian lận Voucher & Biện pháp phòng ngừa

3.1. Rủi ro gian lận dữ liệu đầu vào

Chuỗi rỗng / Chuỗi khoảng trắng ("", "   "):

Vấn đề: Trong JavaScript, Number("") hay Number("   ") tự động bị ép kiểu ngầm định về số 0. Nếu kiểm tra cự ly giao hàng hoặc số lượng bằng điều kiện distance <= 5 mà dữ liệu thô là "", biểu thức vẫn trả về true.

Hậu quả: Khách hàng có thể lợi dụng việc truyền tham số rỗng để vượt qua các bước kiểm tra cự ly hoặc giá trị tối thiểu.

Chuỗi chứa ký tự không hợp lệ ("100k", "undefined"):

Vấn đề: Ép kiểu Number("100k") sẽ cho kết quả NaN. Trong các toán tử so sánh (NaN >= 100000), kết quả luôn là false. Tuy nhiên, nếu thực hiện phép tính cộng/trừ với NaN, toàn bộ số tiền thanh toán cuối cùng sẽ biến thành NaN.

3.2. Giải pháp phòng ngừa không dùng hàm/if-else

Chuẩn hóa giá trị mã voucher: Sử dụng toán tử so sánh tuyệt đối === trực tiếp với chuỗi định dạng chuẩn để ngăn ngừa việc lọt chuỗi rỗng hay kiểu dữ liệu lạ.

Chặn lỗi NaN bằng cờ an toàn: Sử dụng !Number.isNaN() kết hợp toán tử && trong điều kiện cờ hiệu để vô hiệu hóa toàn bộ voucher nếu phát hiện bất kỳ tham số đầu vào nào bị hỏng khi ép kiểu.