import threading as _threading

_threading.stack_size(64 * 1024 * 1024)


def run_limited(task, seconds, message):
    """Chạy task tối đa seconds giây; quá giờ thì test thất bại với lời nhắn message."""
    box, errors = [], []

    def target():
        try:
            box.append(task())
        except BaseException as error:
            errors.append(error)

    worker = _threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(seconds)
    if errors:
        raise errors[0]
    assert box, message
    return box[0]


import random
from thu_nho_hai_chieu import average_wrong, counter_overflow, explain, minimal_case, over_limit_wrong, shrink_list, shrink_values


def test_kich_ban_cua_de():
    assert explain([12, 7, 9], average_wrong) == "[12, 7, 9] → [0, 1] (2 phần tử, tổng 1)"
    assert explain([40, 100, 250, 100, 3], over_limit_wrong) == "[40, 100, 250, 100, 3] → [100] (1 phần tử, tổng 100)"
    assert explain([200, 30, 100, 90], counter_overflow) == "[200, 30, 100, 90] → [166, 90] (2 phần tử, tổng 256)"
    assert explain([10, 20, 30], average_wrong) == "[10, 20, 30]: bộ này không làm lộ lỗi"


def test_shrink_list():
    assert shrink_list([200, 30, 100, 90], counter_overflow) == [200, 90]
    assert shrink_list([12, 7, 9], average_wrong) == [12, 9]
    assert shrink_list([100], over_limit_wrong) == [100]
    assert shrink_list([5, 5, 7, 7], lambda d: len(set(d)) < len(d)) == [7, 7]


def test_shrink_values():
    assert shrink_values([200, 90], counter_overflow) == [166, 90]
    assert shrink_values([12, 9], average_wrong) == [0, 1]
    assert shrink_values([100], over_limit_wrong) == [100]
    assert shrink_values([9, 9], lambda d: d[0] + d[1] >= 10) == [1, 9]
    assert shrink_values([300], counter_overflow) == [256]
    assert shrink_values([], counter_overflow) == []


def test_khong_sua_du_lieu_cua_nguoi_goi():
    data = [200, 30, 100, 90]
    shrink_list(data, counter_overflow)
    shrink_values(data, counter_overflow)
    minimal_case(data, counter_overflow)
    assert data == [200, 30, 100, 90]
    same = [100]
    assert shrink_list(same, over_limit_wrong) is not same
    assert shrink_values(same, over_limit_wrong) is not same


def test_khong_giam_xuong_so_am():
    assert run_limited(lambda: shrink_values([3, 2], lambda d: True), 2, "giá trị bị giảm mãi xuống số âm") == [0, 0]


def test_minimal_case_lap_lai_hai_chieu():
    two = lambda d: len(d) >= 2 and d[0] + d[-1] >= 4 or (len(d) == 1 and d[0] >= 3)
    assert minimal_case([5, 8, 6], two) == [3]
    assert minimal_case([], counter_overflow) is None
    assert minimal_case([255], counter_overflow) is None


def test_ket_qua_khong_thu_nho_them_duoc():
    rng = random.Random(23)
    for _ in range(150):
        data = [rng.randint(0, 120) for _ in range(rng.randint(0, 6))]
        for fails in (average_wrong, over_limit_wrong, counter_overflow):
            small = minimal_case(data, fails)
            if small is None:
                assert not fails(data)
                continue
            assert fails(small)
            assert all(not fails(small[:k] + small[k + 1:]) for k in range(len(small))), f"{data}: {small} vẫn bỏ bớt được"
            assert all(not fails(small[:k] + [small[k] - 1] + small[k + 1:]) for k in range(len(small)) if small[k] > 0), f"{data}: {small} vẫn giảm được"


def test_gia_tri_lon_van_xong_nhanh():
    result = run_limited(lambda: minimal_case([90000, 5, 80000], lambda d: sum(d) > 100000), 2, "quá 2 giây: mỗi bước giảm phải thử nửa giá trị trước khi trừ 1")
    assert sum(result) == 100001
