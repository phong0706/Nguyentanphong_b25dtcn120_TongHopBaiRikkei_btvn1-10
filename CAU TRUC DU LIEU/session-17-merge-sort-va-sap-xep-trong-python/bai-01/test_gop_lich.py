import random
from gop_lich import merge


def test_kich_ban_cua_de():
    left = ["05:30", "07:00", "09:15", "13:00"]
    right = ["06:00", "07:00", "10:30", "22:00"]
    assert merge(left, right) == ["05:30", "06:00", "07:00", "07:00", "09:15", "10:30", "13:00", "22:00"]


def test_ben_phai_con_lai_nhieu():
    assert merge(["05:00"], ["06:00", "07:00", "08:00"]) == ["05:00", "06:00", "07:00", "08:00"]


def test_mot_ben_rong_hai_ben_rong():
    assert merge([], ["06:00", "08:00"]) == ["06:00", "08:00"]
    assert merge(["06:00"], []) == ["06:00"]
    assert merge([], []) == []


def test_khong_sua_dau_vao():
    left, right = ["05:30", "09:15"], ["06:00"]
    merge(left, right)
    assert left == ["05:30", "09:15"] and right == ["06:00"]


def test_200_cap_ngau_nhien():
    rng = random.Random(17)
    for _ in range(200):
        a = sorted("%02d:%02d" % (rng.randint(0, 23), rng.choice((0, 15, 30, 45))) for _ in range(rng.randint(0, 8)))
        b = sorted("%02d:%02d" % (rng.randint(0, 23), rng.choice((0, 15, 30, 45))) for _ in range(rng.randint(0, 8)))
        assert merge(a, b) == sorted(a + b)
