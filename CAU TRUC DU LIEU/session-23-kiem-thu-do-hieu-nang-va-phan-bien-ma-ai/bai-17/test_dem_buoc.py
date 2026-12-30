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


import pytest
from dem_buoc import dup_pairs, dup_set, dup_sorted, guess, step_ratios, steps_table, verdict

FUNCS = [dup_pairs, dup_sorted, dup_set]


@pytest.mark.parametrize("func", FUNCS)
@pytest.mark.parametrize("codes, expected", [
    ([], False), (["A1"], False), (["A1", "A1"], True), (["A1", "B2", "C3"], False),
    (["A1", "B2", "A1", "C3"], True), (["C3", "B2", "A1", "B2"], True), ([5, 3, 9, 1, 3], True),
])
def test_ket_qua_co_lap_hay_khong(func, codes, expected):
    before = list(codes)
    assert func(codes)[0] is expected
    assert codes == before, "không được sửa danh mục"


def test_so_buoc_truong_hop_xau_nhat():
    for size in (0, 1, 2, 10, 100):
        data = list(range(size))
        assert dup_pairs(data) == (False, size * (size - 1) // 2)
        assert dup_sorted(data) == (False, max(size - 1, 0))
        assert dup_set(data) == (False, size)


def test_dung_o_ma_lap_dau_tien():
    assert dup_pairs([7, 7] + list(range(100))) == (True, 1)
    assert dup_set([7, 7] + list(range(100))) == (True, 2)
    assert dup_sorted([7, 7] + list(range(8, 100))) == (True, 1)
    assert dup_pairs(["A1", "B2", "A1", "C3"]) == (True, 2)
    assert dup_sorted(["A1", "B2", "A1", "C3"]) == (True, 1)
    assert dup_set(["A1", "B2", "A1", "C3"]) == (True, 3)
    assert dup_pairs(list(range(50)) + [49]) == (True, 50 * 51 // 2)


def test_steps_table_va_ti_le():
    assert steps_table(dup_pairs, [4, 8, 16]) == [(4, 6), (8, 28), (16, 120)]
    assert steps_table(dup_set, [4, 8]) == [(4, 4), (8, 8)]
    assert steps_table(dup_set, []) == []
    assert step_ratios([(4, 6), (8, 28), (16, 120)]) == [28 / 6, 120 / 28]
    assert step_ratios([(1, 0), (2, 1), (4, 6)]) == [6.0]
    assert step_ratios([(4, 6)]) == []


def test_guess():
    assert [guess(r) for r in (1.0, 1.49, 1.5, 2.99, 3.0, 4.01)] == ["O(1) hoặc O(log n)"] * 2 + ["O(n) hoặc O(n log n)"] * 2 + ["O(n²)"] * 2


def test_verdict_kich_ban():
    sizes = [1000, 2000, 4000, 8000]
    assert verdict("so từng cặp", dup_pairs, sizes) == "so từng cặp: 499500, 1999000, 7998000, 31996000 bước → tỉ lệ cuối 4.00 → O(n²)"
    assert verdict("xếp rồi so kề", dup_sorted, sizes) == "xếp rồi so kề: 999, 1999, 3999, 7999 bước → tỉ lệ cuối 2.00 → O(n) hoặc O(n log n)"
    assert verdict("tập hợp", dup_set, sizes) == "tập hợp: 1000, 2000, 4000, 8000 bước → tỉ lệ cuối 2.00 → O(n) hoặc O(n log n)"
    assert verdict("tập hợp", dup_set, [1000]) == "tập hợp: 1000 bước → chưa đủ số liệu"


def test_200_nghin_ma_trong_2_giay():
    data = list(range(200_000))
    assert run_limited(lambda: dup_set(data), 2, "dup_set quá 2 giây") == (False, 200_000)
    assert run_limited(lambda: dup_sorted(data), 2, "dup_sorted quá 2 giây") == (False, 199_999)
