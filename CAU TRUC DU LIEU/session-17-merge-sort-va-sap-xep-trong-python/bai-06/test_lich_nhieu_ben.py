import random
from lich_nhieu_ben import merge_all


def test_kich_ban_ba_ben():
    data = [["05:30", "09:15", "22:00"], ["06:00", "13:00"], ["07:00", "10:30", "23:00"]]
    assert merge_all(data) == ["05:30", "06:00", "07:00", "09:15", "10:30", "13:00", "22:00", "23:00"]


def test_hai_ben_khong_bo_ben_cuoi():
    assert merge_all([["06:00"], ["05:00"]]) == ["05:00", "06:00"]


def test_mot_ben_tra_list_moi():
    only = ["08:00", "20:00"]
    board = merge_all([only])
    assert board == ["08:00", "20:00"]
    board.append("21:00")
    assert only == ["08:00", "20:00"]


def test_khong_co_ben_va_ben_rong():
    assert merge_all([]) == []
    assert merge_all([[], ["06:00"], []]) == ["06:00"]


def test_khong_sua_dau_vao():
    data = [["05:00", "07:00"], ["06:00"]]
    merge_all(data)
    assert data == [["05:00", "07:00"], ["06:00"]]


def test_100_lan_ngau_nhien():
    rng = random.Random(17)
    for _ in range(100):
        data = [sorted(rng.sample(range(100), rng.randint(0, 5))) for _ in range(rng.randint(0, 6))]
        assert merge_all(data) == sorted(x for s in data for x in s)
