"""Test "ngân sách hiệu năng": chặn một hàm chậm đi theo n trước khi phát hành, trên KiotViet."""


class SimClock:
    """Có sẵn. Đồng hồ giả lập: now() trả thời điểm (giây), spend(s) cho thời gian trôi thêm s giây."""

    def __init__(self):
        self.t = 0.0

    def now(self):
        return self.t

    def spend(self, seconds):
        self.t += seconds


CLOCK = SimClock()
NOISE = [0.003, 0.0, 0.0015, 0.0, 0.001]
RUNS = [0]


def spend_noisy(seconds):
    """Có sẵn. Cho đồng hồ giả lập trôi seconds giây cộng phần máy làm chậm của lần chạy này."""
    CLOCK.spend(seconds + NOISE[RUNS[0] % 5])
    RUNS[0] += 1


def make_list(n):
    """Có sẵn. Tạo dữ liệu n phần tử (tốn 1 giây trên đồng hồ giả lập)."""
    CLOCK.spend(1.0)
    return [0] * n


def sim_linear(data):
    """Có sẵn. Hàm giả lập O(n): 1 mili giây cho mỗi 1.000 phần tử."""
    spend_noisy(0.001 * len(data) / 1000)


def sim_quadratic(data):
    """Có sẵn. Hàm giả lập O(n²): 1 mili giây ở 1.000 phần tử."""
    spend_noisy(0.001 * (len(data) / 1000) ** 2)


def sim_regressed(data):
    """Có sẵn. Hàm O(n) vừa bị sửa hỏng: từ 4.000 phần tử trở lên chạy theo O(n²)."""
    size = len(data) / 1000
    spend_noisy(0.001 * size if size < 4 else 0.001 * size * size / 4 * 1.5)


def measure(func, make_input, sizes, repeat=5, clock=None):
    """Bảng (n, mili giây): mỗi n tạo dữ liệu một lần ngoài phần bấm giờ, chạy repeat lần, giữ lần nhỏ nhất."""
    raise NotImplementedError


def check_sizes(sizes):
    """Báo ValueError("cần ít nhất 3 kích thước gấp đôi dần") nếu sizes không đạt; đạt thì không trả gì."""
    raise NotImplementedError


def assert_scales(func, make_input, sizes, max_ratio, repeat=5, clock=None):
    """Đo func; tỉ lệ đầu tiên vượt max_ratio thì báo AssertionError kèm tỉ lệ, kích thước và ngân sách; đạt thì trả bảng số đo."""
    raise NotImplementedError


def budget_report(checks, sizes, clock=None):
    """Mỗi mục (tên, hàm, hàm tạo dữ liệu, ngân sách) cho một dòng "đạt" hoặc "KHÔNG ĐẠT"; một mục không đạt không làm dừng các mục sau."""
    raise NotImplementedError


if __name__ == "__main__":
    sizes = [1000, 2000, 4000, 8000]
    checks = [("tìm mã hàng", sim_linear, make_list, 2.5), ("lọc mã lặp", sim_quadratic, make_list, 2.5),
              ("lọc mã lặp, ngân sách O(n²)", sim_quadratic, make_list, 4.5), ("báo cáo ca", sim_regressed, make_list, 2.5)]
    for line in budget_report(checks, sizes, clock=CLOCK.now):
        print(line)
    try:
        assert_scales(sim_linear, make_list, [1000, 3000, 9000], 2.5, clock=CLOCK.now)
    except ValueError as error:
        print("ValueError:", error)
