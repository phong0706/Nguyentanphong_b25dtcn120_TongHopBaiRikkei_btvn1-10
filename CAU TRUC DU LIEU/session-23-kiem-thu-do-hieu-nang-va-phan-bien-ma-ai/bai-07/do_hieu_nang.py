class SimClock:
    # Có sẵn. Đồng hồ giả lập: now() trả thời điểm hiện tại (giây), spend(s) cho thời gian trôi thêm s giây.
    def __init__(self):
        self.t = 0.0

    def now(self):
        return self.t

    def spend(self, seconds):
        self.t += seconds


CLOCK = SimClock()
NOISE = [0.004, 0.0, 0.001, 0.0005, 0.002]  # lần chạy thứ k bị máy làm chậm thêm NOISE[k % 5] giây
RUNS = [0]


def load_catalog(n):
    # Có sẵn. Tạo danh mục n mã hàng; việc tạo tốn 0.05 giây cho mỗi 1.000 mã.
    CLOCK.spend(0.05 * n / 1000)
    return list(range(n))


def scan_catalog(catalog):
    # Có sẵn. Quét cả danh mục: tốn 0.002 giây cho mỗi 1.000 mã, cộng thêm phần máy làm chậm.
    CLOCK.spend(0.002 * len(catalog) / 1000 + NOISE[RUNS[0] % 5])
    RUNS[0] += 1


def measure(func, make_input, sizes, repeat=5, clock=None):
    # Bảng (n, mili giây): mỗi n tạo dữ liệu một lần ngoài phần bấm giờ, chạy func repeat lần, giữ lần nhỏ nhất.
    if clock is None:
        import time
        clock = time.perf_counter
    rows = []
    for n in sizes:
        best = 0
        for _ in range(repeat):
            start = clock()
            data = make_input(n)
            func(data)
            elapsed = clock() - start
            if elapsed > best:
                best = elapsed
        rows.append((n, best))
    return rows


def table(rows):
    # Các dòng của bảng số đo: n, mili giây (3 chữ số thập phân), tỉ lệ so với dòng trên (1 chữ số).
    lines = []
    for k, (n, ms) in enumerate(rows):
        ratio = "" if k == 0 else f" | x{ms / rows[k - 1][1]:.1f}"
        lines.append(f"{n:>5} | {ms:.3f} ms{ratio}")
    return lines


if __name__ == "__main__":
    rows = measure(scan_catalog, load_catalog, [1000, 2000, 4000, 8000], clock=CLOCK.now)
    for line in table(rows):
        print(line)
