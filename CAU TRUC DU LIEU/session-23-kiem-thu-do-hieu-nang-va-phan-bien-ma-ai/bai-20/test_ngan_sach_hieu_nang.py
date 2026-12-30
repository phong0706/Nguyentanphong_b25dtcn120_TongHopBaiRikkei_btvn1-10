import pytest
import ngan_sach_hieu_nang as m
from ngan_sach_hieu_nang import SimClock, assert_scales, budget_report, check_sizes, measure


class Lab:
    def __init__(self, cost, noise=(0.0,)):
        self.clock = SimClock()
        self.cost, self.noise, self.ran, self.made = cost, noise, 0, []

    def make(self, n):
        self.made.append(n)
        self.clock.spend(9.0)
        return [0] * n

    def func(self, data):
        self.clock.spend(self.cost(len(data)) + self.noise[self.ran % len(self.noise)])
        self.ran += 1


def reset():
    m.CLOCK.t = 0.0
    m.RUNS[0] = 0


def test_measure():
    lab = Lab(lambda n: n * 0.001, (0.4, 0.0, 0.2))
    rows = measure(lab.func, lab.make, [10, 20, 40], repeat=3, clock=lab.clock.now)
    assert [n for n, ms in rows] == [10, 20, 40]
    assert [ms for n, ms in rows] == pytest.approx([10.0, 20.0, 40.0])
    assert lab.made == [10, 20, 40] and lab.ran == 9


@pytest.mark.parametrize("sizes", [[], [1000], [1000, 2000], [1000, 3000, 9000], [1000, 2000, 4000, 9000], [4000, 2000, 1000]])
def test_check_sizes_bao_loi(sizes):
    with pytest.raises(ValueError, match="cần ít nhất 3 kích thước gấp đôi dần"):
        check_sizes(sizes)


def test_check_sizes_dat():
    assert check_sizes([1000, 2000, 4000]) is None
    assert check_sizes([5, 10, 20, 40, 80]) is None


def test_assert_scales_dat_tra_bang_so_do():
    lab = Lab(lambda n: n * 0.001)
    rows = assert_scales(lab.func, lab.make, [10, 20, 40], 2.5, clock=lab.clock.now)
    assert [ms for n, ms in rows] == pytest.approx([10.0, 20.0, 40.0])


def test_assert_scales_vuot_ngan_sach():
    lab = Lab(lambda n: n * n * 0.001)
    with pytest.raises(AssertionError) as caught:
        assert_scales(lab.func, lab.make, [10, 20, 40], 2.5, clock=lab.clock.now)
    assert str(caught.value) == "tỉ lệ 4.0 ở n = 20 vượt ngân sách 2.5"
    lab = Lab(lambda n: 0.01 if n < 40 else 0.031)
    with pytest.raises(AssertionError, match="tỉ lệ 3.1 ở n = 40 vượt ngân sách 3"):
        assert_scales(lab.func, lab.make, [10, 20, 40, 80], 3, clock=lab.clock.now)


def test_dung_bang_ngan_sach_van_dat():
    lab = Lab(lambda n: n * 0.5)
    assert len(assert_scales(lab.func, lab.make, [2, 4, 8], 2.0, clock=lab.clock.now)) == 3


def test_kich_thuoc_sai_thi_khong_do():
    lab = Lab(lambda n: n * 0.001)
    with pytest.raises(ValueError):
        assert_scales(lab.func, lab.make, [10, 30, 90], 2.5, clock=lab.clock.now)
    assert lab.made == [] and lab.ran == 0, "phải kiểm tra kích thước trước khi đo"


def test_budget_report_kich_ban():
    reset()
    sizes = [1000, 2000, 4000, 8000]
    checks = [("tìm mã hàng", m.sim_linear, m.make_list, 2.5), ("lọc mã lặp", m.sim_quadratic, m.make_list, 2.5),
              ("lọc mã lặp, ngân sách O(n²)", m.sim_quadratic, m.make_list, 4.5), ("báo cáo ca", m.sim_regressed, m.make_list, 2.5)]
    assert budget_report(checks, sizes, clock=m.CLOCK.now) == [
        "tìm mã hàng: đạt (tỉ lệ lớn nhất 2.0, ngân sách 2.5)",
        "lọc mã lặp: KHÔNG ĐẠT (tỉ lệ 4.0 ở n = 2000 vượt ngân sách 2.5)",
        "lọc mã lặp, ngân sách O(n²): đạt (tỉ lệ lớn nhất 4.0, ngân sách 4.5)",
        "báo cáo ca: KHÔNG ĐẠT (tỉ lệ 3.0 ở n = 4000 vượt ngân sách 2.5)",
    ]
    assert budget_report([], sizes) == []


def test_dong_ho_that():
    rows = assert_scales(sum, lambda n: list(range(n)), [2000, 4000, 8000], 50)
    assert len(rows) == 3
