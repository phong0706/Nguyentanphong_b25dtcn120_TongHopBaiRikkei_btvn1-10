import random
from thu_nho import fails, shrink, shrink_report


def minimal(data, check):
    return check(data) and all(not check(data[:k] + data[k + 1:]) for k in range(len(data)))


def test_kich_ban_cua_de():
    shift = [120, 85, 120, 60, 85, 300]
    assert shrink(shift, fails) == [85, 85]
    assert shrink_report(shift, fails) == "[120, 85, 120, 60, 85, 300] → [85, 85] (bỏ 4 phần tử)"
    assert shrink_report([55, 55, 70, 70], fails) == "[55, 55, 70, 70] → [70, 70] (bỏ 2 phần tử)"
    assert shrink_report([0, 40, 0], fails) == "[0, 40, 0]: bộ này không làm lộ lỗi"
    assert shift == [120, 85, 120, 60, 85, 300], "không được sửa danh sách của người gọi"


def test_bo_da_nho_nhat_giu_nguyen():
    assert shrink([70, 70], fails) == [70, 70]
    assert shrink_report([70, 70], fails) == "[70, 70] → [70, 70] (bỏ 0 phần tử)"


def test_bo_khong_lo_loi():
    assert shrink_report([], fails) == "[]: bộ này không làm lộ lỗi"
    assert shrink_report([10, 20, 30], fails) == "[10, 20, 30]: bộ này không làm lộ lỗi"


def test_dieu_kien_khac():
    over = lambda data: sum(data) >= 10
    assert shrink([9, 1, 1, 9], over) == [1, 9]
    assert shrink([3, 3, 3, 3], over) == [3, 3, 3, 3]
    assert shrink([4, 6, 10], over) == [10]
    has_seven = lambda data: 7 in data
    assert shrink([1, 7, 2, 7, 3], has_seven) == [7]
    unsorted = lambda data: data != sorted(data)
    assert shrink([3, 1, 2], unsorted) == [3, 2], "bỏ một phần tử thì các phần tử còn lại phải giữ đúng thứ tự"


def test_ket_qua_luon_nho_nhat():
    rng = random.Random(23)
    tried = 0
    for _ in range(300):
        data = [rng.randint(0, 4) * 10 for _ in range(rng.randint(0, 7))]
        if not fails(data):
            continue
        tried += 1
        before = list(data)
        small = shrink(data, fails)
        assert minimal(small, fails), f"{before} thu nhỏ còn {small}: vẫn bỏ bớt được"
        assert data == before
        assert len(small) == 2 and small[0] == small[1] != 0
    assert tried > 100


def test_so_lan_goi_fails_co_gioi_han():
    calls = []

    def counting(data):
        calls.append(1)
        return len(data) >= 3

    assert shrink(list(range(30)), counting) == [27, 28, 29]
    assert len(calls) <= 30 * 31
