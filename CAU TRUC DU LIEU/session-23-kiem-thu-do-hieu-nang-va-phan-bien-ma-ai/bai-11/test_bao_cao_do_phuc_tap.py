import pytest
from bao_cao_do_phuc_tap import column, doubling, matches, ratios, report

PAIRS = [(1000, 1.954), (2000, 7.886), (4000, 32.055), (8000, 128.966)]
BY_SET = [(1000, 0.045), (2000, 0.097), (4000, 0.189), (8000, 0.361)]
BISECT = [(1000, 0.004), (2000, 0.004), (4000, 0.005)]


def test_ratios():
    assert ratios([(1, 2.0), (2, 4.0), (4, 16.0)]) == [2.0, 4.0]
    assert ratios([]) == [] and ratios([(1000, 5.0)]) == []


@pytest.mark.parametrize("rows, expected", [
    (PAIRS, True),
    (BISECT, True),
    ([(1000, 1.0), (2000, 2.0)], False),
    ([], False),
    ([(1000, 1.0), (3000, 3.0), (9000, 9.0)], False),
    ([(1000, 1.0), (2000, 2.0), (4000, 4.0), (9000, 9.0)], False),
    ([(8000, 1.0), (4000, 2.0), (2000, 4.0)], False),
])
def test_doubling(rows, expected):
    assert doubling(rows) is expected


@pytest.mark.parametrize("theory, rows, expected", [
    ("O(n²)", PAIRS, True),
    ("O(n)", PAIRS, False),
    ("O(n)", BY_SET, True),
    ("O(n log n)", BY_SET, True),
    ("O(n²)", BY_SET, False),
    ("O(log n)", BISECT, True),
    ("O(1)", BISECT, True),
    ("O(n)", BISECT, False),
    ("O(n)", [(1, 1.0), (2, 2.5), (4, 5.0)], True),
    ("O(n)", [(1, 1.0), (2, 2.7), (4, 5.4)], False),
    ("O(n²)", [(1, 1.0), (2, 2.9), (4, 11.6)], True),
    ("O(n²)", [(1, 1.0), (2, 2.7), (4, 10.8)], False),
    ("O(n)", [(1000, 3.0)], False),
])
def test_matches(theory, rows, expected):
    assert matches(theory, rows) is expected


def test_column():
    assert column("unique_brute", "O(n²)", "O(1)", PAIRS) == ["`unique_brute`", "O(n²)", "O(1)", "1.954; 7.886; 32.055; 128.966", "4.0; 4.1; 4.0", "có, quanh 4"]
    assert column("find_bisect", "O(n)", "O(1)", BISECT)[-2:] == ["1.0; 1.2", "KHÔNG, lý thuyết cần quanh 2"]
    assert column("f", "O(n)", "O(1)", [(1000, 0.020), (3000, 0.061), (9000, 0.180)])[-1] == "chưa kết luận: cần ít nhất 3 kích thước gấp đôi dần"
    assert column("f", "O(n)", "O(n)", []) == ["`f`", "O(n)", "O(n)", "", "", "chưa kết luận: cần ít nhất 3 kích thước gấp đôi dần"]


def test_report_kich_ban():
    lines = report("Lọc mã hàng lặp trong phiếu kiểm kho", ("unique_brute", "O(n²)", "O(1)", PAIRS), ("unique_fast", "O(n)", "O(n)", BY_SET))
    assert lines == [
        "### Lọc mã hàng lặp trong phiếu kiểm kho",
        "",
        "| Mục | Lời giải vét cạn | Lời giải tối ưu |",
        "|---|---|---|",
        "| Hàm | `unique_brute` | `unique_fast` |",
        "| Thời gian (lý thuyết) | O(n²) | O(n) |",
        "| Bộ nhớ phụ | O(1) | O(n) |",
        "| Số đo (ms) | 1.954; 7.886; 32.055; 128.966 | 0.045; 0.097; 0.189; 0.361 |",
        "| Tỉ lệ khi n gấp đôi | 4.0; 4.1; 4.0 | 2.2; 1.9; 1.9 |",
        "| Khớp lý thuyết? | có, quanh 4 | có, quanh 2 |",
        "",
        "Ở n = 8000, lời giải tối ưu nhanh hơn 357 lần.",
    ]


def test_report_khong_co_dong_nhanh_hon_khi_hai_bang_lech():
    lines = report("X", ("a", "O(n)", "O(1)", PAIRS), ("b", "O(n)", "O(1)", BISECT))
    assert len(lines) == 10 and lines[-1].startswith("| Khớp lý thuyết?")
    assert len(report("X", ("a", "O(n)", "O(1)", []), ("b", "O(n)", "O(1)", []))) == 10


def test_khong_sua_bang_so_do():
    rows = list(PAIRS)
    report("X", ("a", "O(n²)", "O(1)", rows), ("b", "O(n)", "O(n)", BY_SET))
    assert rows == PAIRS
