import pytest
import do_hieu_nang as m
from do_hieu_nang import SimClock, measure, table


class Lab:
    """Phòng đo giả lập: func tốn cost(n) giây cộng nhiễu, make_input tốn 3 giây."""

    def __init__(self, cost, noise):
        self.clock = SimClock()
        self.cost, self.noise = cost, noise
        self.made, self.ran = [], 0

    def make(self, n):
        self.made.append(n)
        self.clock.spend(3.0)
        return [0] * n

    def func(self, data):
        self.clock.spend(self.cost(len(data)) + self.noise[self.ran % len(self.noise)])
        self.ran += 1


def close(rows, expected):
    assert [n for n, ms in rows] == [n for n, ms in expected]
    for (n, ms), (n2, ms2) in zip(rows, expected):
        assert ms == pytest.approx(ms2), f"n = {n}: đo được {ms}, đúng là {ms2}"


def test_kich_ban_cua_de():
    m.CLOCK.t = 0.0
    m.RUNS[0] = 0
    rows = measure(m.scan_catalog, m.load_catalog, [1000, 2000, 4000, 8000], clock=m.CLOCK.now)
    assert table(rows) == [" 1000 | 2.000 ms", " 2000 | 4.000 ms | x2.0", " 4000 | 8.000 ms | x2.0", " 8000 | 16.000 ms | x2.0"]


def test_khong_bam_gio_phan_tao_du_lieu():
    lab = Lab(lambda n: n * 0.001, [0.0])
    close(measure(lab.func, lab.make, [10, 20], repeat=3, clock=lab.clock.now), [(10, 10.0), (20, 20.0)])


def test_tao_du_lieu_mot_lan_moi_kich_thuoc():
    lab = Lab(lambda n: 0.001, [0.0])
    measure(lab.func, lab.make, [5, 6, 7], repeat=4, clock=lab.clock.now)
    assert lab.made == [5, 6, 7] and lab.ran == 12


def test_giu_lan_nho_nhat():
    lab = Lab(lambda n: 0.010, [0.5, 0.2, 0.0, 0.3])
    close(measure(lab.func, lab.make, [1], repeat=4, clock=lab.clock.now), [(1, 10.0)])
    lab = Lab(lambda n: 0.010, [0.0, 0.2, 0.9])
    close(measure(lab.func, lab.make, [1], repeat=3, clock=lab.clock.now), [(1, 10.0)])


def test_doi_ra_mili_giay_va_repeat_1():
    lab = Lab(lambda n: 0.25, [0.0])
    close(measure(lab.func, lab.make, [1], repeat=1, clock=lab.clock.now), [(1, 250.0)])


def test_khong_co_kich_thuoc_nao():
    lab = Lab(lambda n: 0.25, [0.0])
    assert measure(lab.func, lab.make, [], clock=lab.clock.now) == []
    assert table([]) == []


def test_dong_ho_that_van_chay_duoc():
    rows = measure(sorted, lambda n: list(range(n)), [100, 200], repeat=2)
    assert [n for n, ms in rows] == [100, 200] and all(ms >= 0 for n, ms in rows)
