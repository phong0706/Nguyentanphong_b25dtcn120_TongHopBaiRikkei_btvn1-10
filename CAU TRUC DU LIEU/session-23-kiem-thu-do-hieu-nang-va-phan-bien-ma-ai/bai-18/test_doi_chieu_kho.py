import random
import pytest
from doi_chieu_kho import StockBrute, StockFast, StockV1, audit, first_diff, random_ops, run_ops, shrink_ops

OPS = [("add", "SP1", 3), ("remove", "SP1", 5), ("remove", "SP1", 3), ("quantity", "SP1"), ("codes",)]


def test_stock_fast_kich_ban():
    assert run_ops(StockFast(), OPS) == [None, False, True, 0, []]
    assert run_ops(StockBrute(), OPS) == [None, False, True, 0, []]
    assert run_ops(StockV1(), OPS) == [None, False, False, 3, ["SP1"]]


def test_stock_fast_cac_truong_hop():
    stock = StockFast()
    assert stock.quantity("SP9") == 0 and stock.codes() == [] and stock.remove("SP9", 1) is False
    assert stock.add("SP2", 4) is None and stock.add("SP1", 1) is None and stock.add("SP2", 2) is None
    assert stock.codes() == ["SP1", "SP2"] and stock.quantity("SP2") == 6
    assert stock.remove("SP2", 7) is False and stock.quantity("SP2") == 6
    assert stock.remove("SP2", 6) is True and stock.codes() == ["SP1"] and stock.quantity("SP2") == 0
    assert stock.add("SP2", 1) is None and stock.codes() == ["SP1", "SP2"]


def test_hai_kho_doc_lap():
    first, second = StockFast(), StockFast()
    first.add("SP1", 5)
    assert second.quantity("SP1") == 0


def test_random_ops():
    assert random_ops(random.Random(23), 4) == [('quantity', 'SP1'), ('add', 'SP3', 3), ('codes',), ('codes',)]
    assert random_ops(random.Random(23), 40) == random_ops(random.Random(23), 40)
    assert random_ops(random.Random(23), 0) == []
    kinds = set()
    for op in random_ops(random.Random(5), 600):
        kinds.add(op[0])
        assert len(op) == {"add": 3, "remove": 3, "quantity": 2, "codes": 1}[op[0]]
        if len(op) >= 2:
            assert op[1] in ("SP1", "SP2", "SP3")
        if len(op) == 3:
            assert 1 <= op[2] <= 4
    assert kinds == {"add", "remove", "quantity", "codes"}


def test_first_diff():
    assert first_diff(StockV1, StockBrute, OPS) == 3
    assert first_diff(StockFast, StockBrute, OPS) is None
    assert first_diff(StockV1, StockBrute, []) is None
    assert first_diff(StockV1, StockBrute, [("add", "SP1", 2), ("remove", "SP1", 1), ("codes",)]) is None
    assert first_diff(StockV1, StockBrute, [("add", "SP1", 2), ("remove", "SP1", 2)]) == 2


def test_shrink_ops():
    small = shrink_ops(OPS, StockV1, StockBrute)
    assert small == [("add", "SP1", 3), ("remove", "SP1", 3)]
    assert OPS[1] == ("remove", "SP1", 5) and len(OPS) == 5, "không được sửa chuỗi của người gọi"
    assert shrink_ops([("add", "SP2", 1), ("add", "SP2", 1), ("codes",), ("remove", "SP2", 2)], StockV1, StockBrute) == [("add", "SP2", 1), ("add", "SP2", 1), ("remove", "SP2", 2)]


def test_audit():
    assert audit("StockFast", StockFast, StockBrute, 23, 100, 12) == "StockFast: khớp cả 100 chuỗi"
    line = audit("StockV1", StockV1, StockBrute, 23, 100, 12)
    rng = random.Random(23)
    number = 0
    while True:
        number += 1
        ops = random_ops(rng, 12)
        if first_diff(StockV1, StockBrute, ops) is not None:
            break
    assert line == f"StockV1: khác nhau ở chuỗi số {number}, thu nhỏ còn {shrink_ops(ops, StockV1, StockBrute)}"
    small = shrink_ops(ops, StockV1, StockBrute)
    assert first_diff(StockV1, StockBrute, small) is not None
    assert all(first_diff(StockV1, StockBrute, small[:k] + small[k + 1:]) is None for k in range(len(small)))


@pytest.mark.parametrize("seed", [1, 2, 3, 4, 5])
def test_stock_fast_khop_doi_chung_tren_chuoi_dai(seed):
    ops = random_ops(random.Random(seed), 400)
    assert run_ops(StockFast(), ops) == run_ops(StockBrute(), ops)
