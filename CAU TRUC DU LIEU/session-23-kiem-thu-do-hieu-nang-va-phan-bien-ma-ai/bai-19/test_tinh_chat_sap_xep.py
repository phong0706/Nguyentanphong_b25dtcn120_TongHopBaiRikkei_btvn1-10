import random
import pytest
from tinh_chat_sap_xep import PROPERTIES, audit, check_sort, is_sorted, is_stable, random_orders, same_items, sort_ok, sort_v1, sort_v2, sort_v3, sort_v4

DAY = [(250, "D1"), (120, "D2"), (250, "D3"), (90, "D4"), (120, "D5")]


def test_is_sorted():
    assert is_sorted([]) and is_sorted([(5, "D1")]) and is_sorted([(1, "D2"), (1, "D1"), (4, "D3")])
    assert not is_sorted([(2, "D1"), (1, "D2")]) and not is_sorted([(1, "D1"), (3, "D2"), (2, "D3")])


def test_same_items():
    assert same_items([], []) and same_items(DAY, list(reversed(DAY)))
    assert not same_items(DAY, DAY[:-1]) and not same_items(DAY[:-1], DAY)
    assert not same_items([(1, "D1"), (1, "D1"), (2, "D2")], [(1, "D1"), (2, "D2"), (2, "D2")])
    assert not same_items([(1, "D1")], [(1, "D9")])
    assert same_items([(1, "D1"), (1, "D1")], [(1, "D1"), (1, "D1")])


def test_is_stable():
    assert is_stable(DAY, [(90, "D4"), (120, "D2"), (120, "D5"), (250, "D1"), (250, "D3")])
    assert not is_stable(DAY, [(90, "D4"), (120, "D5"), (120, "D2"), (250, "D1"), (250, "D3")])
    assert not is_stable(DAY, [(90, "D4"), (120, "D2"), (120, "D5"), (250, "D3"), (250, "D1")])
    assert is_stable([], []) and is_stable([(1, "D1")], [(1, "D1")])
    assert is_stable([(2, "D1"), (1, "D2")], [(2, "D1"), (1, "D2")]), "ổn định không đòi hỏi đã xếp"


def test_check_sort_kich_ban():
    assert check_sort(sort_ok, DAY) == []
    assert check_sort(sort_v1, DAY) == ["đủ phần tử", "ổn định"]
    assert check_sort(sort_v2, DAY) == ["ổn định"]
    assert check_sort(sort_v3, DAY) == ["đã xếp"]
    assert check_sort(sort_v4, DAY) == ["không sửa đầu vào"]
    assert DAY[0] == (250, "D1") and len(DAY) == 5


def test_check_sort_cac_truong_hop_khac():
    assert check_sort(lambda orders: orders[5], []) == ["báo lỗi IndexError"]
    assert check_sort(lambda orders: [], DAY) == ["đủ phần tử", "ổn định"]
    assert check_sort(lambda orders: orders, [(1, "D1")]) == ["không sửa đầu vào"]
    assert check_sort(lambda orders: list(orders), [(2, "D1"), (1, "D2")]) == ["đã xếp"]
    assert check_sort(sort_ok, []) == []
    assert all(item in PROPERTIES for item in check_sort(sort_v1, DAY))


def test_random_orders():
    assert random_orders(random.Random(23)) == [(2, "D1"), (1, "D2"), (1, "D3"), (3, "D4"), (2, "D5"), (2, "D6")]
    rng = random.Random(5)
    sizes = set()
    for _ in range(300):
        orders = random_orders(rng)
        sizes.add(len(orders))
        assert [code for value, code in orders] == ["D" + str(k) for k in range(1, len(orders) + 1)]
        assert all(1 <= value <= 3 for value, code in orders)
    assert sizes == set(range(7))


def test_audit():
    assert audit("sort_ok", sort_ok, 23, 200) == "sort_ok: đạt cả 4 tính chất trên 200 bộ"
    assert audit("sorted", lambda orders: sorted(orders, key=lambda order: order[0]), 23, 200) == "sorted: đạt cả 4 tính chất trên 200 bộ"
    line = audit("sort_v4", sort_v4, 23, 200)
    assert line == "sort_v4: không sửa đầu vào sai 200/200 bộ"
    assert audit("hỏng", lambda orders: orders[9], 23, 50) == "hỏng: báo lỗi IndexError sai 50/50 bộ"
    v2 = audit("sort_v2", sort_v2, 23, 200)
    assert v2.startswith("sort_v2: ổn định sai ") and v2.endswith("/200 bộ") and ";" not in v2


@pytest.mark.parametrize("func, expected", [(sort_v1, {"đủ phần tử", "ổn định"}), (sort_v2, {"ổn định"}), (sort_v3, {"đã xếp"}), (sort_v4, {"không sửa đầu vào"})])
def test_moi_ban_loi_bi_bat_dung_tinh_chat(func, expected):
    rng = random.Random(7)
    found = set()
    for _ in range(300):
        found.update(check_sort(func, random_orders(rng)))
    assert found == expected
