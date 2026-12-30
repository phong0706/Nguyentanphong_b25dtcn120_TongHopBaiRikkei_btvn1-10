import pytest
from doc_ti_le import guess, ratios, verdict

SCAN = [(1000, 0.020), (2000, 0.041), (4000, 0.080), (8000, 0.163)]
PAIRS = [(1000, 1.95), (2000, 7.89), (4000, 32.06), (8000, 128.97)]
BISECT = [(1000, 0.0004), (2000, 0.0004), (4000, 0.0005), (8000, 0.0005)]


def test_kich_ban_cua_de():
    assert verdict(SCAN) == "tỉ lệ [2.0, 2.0, 2.0] → O(n) hoặc O(n log n)"
    assert verdict(PAIRS) == "tỉ lệ [4.0, 4.1, 4.0] → O(n²)"
    assert verdict(BISECT) == "tỉ lệ [1.0, 1.2, 1.0] → O(1) hoặc O(log n)"
    assert verdict([(1000, 0.5)]) == "chưa đủ số đo (cần ít nhất 2 kích thước)"


def test_ratios_chia_cho_dong_ngay_truoc():
    assert ratios([(1, 2.0), (2, 4.0), (4, 16.0)]) == [2.0, 4.0]
    assert ratios([(1, 5.0), (2, 5.0)]) == [1.0]


@pytest.mark.parametrize("rows", [[], [(1000, 3.2)]])
def test_chua_du_so_do(rows):
    assert ratios(rows) == []
    assert verdict(rows) == "chưa đủ số đo (cần ít nhất 2 kích thước)"


@pytest.mark.parametrize("ratio, expected", [
    (0.7, "O(1) hoặc O(log n)"),
    (1.0, "O(1) hoặc O(log n)"),
    (1.49, "O(1) hoặc O(log n)"),
    (1.5, "O(n) hoặc O(n log n)"),
    (2.3, "O(n) hoặc O(n log n)"),
    (2.99, "O(n) hoặc O(n log n)"),
    (3.0, "O(n²)"),
    (4.9, "O(n²)"),
])
def test_guess(ratio, expected):
    assert guess(ratio) == expected


def test_nhan_dinh_theo_ti_le_cuoi():
    assert verdict([(1, 1.0), (2, 4.4), (4, 8.6)]) == "tỉ lệ [4.4, 2.0] → O(n) hoặc O(n log n)"


def test_khong_sua_bang_so_do():
    rows = list(PAIRS)
    verdict(rows)
    assert rows == PAIRS
