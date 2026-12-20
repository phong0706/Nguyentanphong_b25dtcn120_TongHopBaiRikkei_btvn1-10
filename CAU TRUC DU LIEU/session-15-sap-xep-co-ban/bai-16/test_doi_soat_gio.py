import random
import time
import pytest
from doi_soat_gio import same_items_v1, same_items_v2, compare_carts

BOTH = (same_items_v1, same_items_v2)


@pytest.mark.parametrize("func", BOTH)
def test_khop_khac_thu_tu(func):
    assert func(["B", "A", "A", "C"], ["A", "C", "B", "A"]) is True
    assert func([], []) is True


@pytest.mark.parametrize("func", BOTH)
def test_so_lan_khac_nhau(func):
    assert func(["A", "A", "B"], ["A", "B", "B"]) is False
    assert func(["A", "B"], ["A", "B", "B"]) is False


@pytest.mark.parametrize("func", BOTH)
def test_khong_sua_gio_va_ngau_nhien(func):
    rng = random.Random(16)
    for _ in range(300):
        a = [rng.choice("ABCDE") for _ in range(rng.randint(0, 8))]
        b = a[:]
        rng.shuffle(b)
        if rng.random() < 0.5 and b:
            b[rng.randrange(len(b))] = rng.choice("ABCDEF")
        sa, sb = a[:], b[:]
        assert func(a, b) == (sorted(a) == sorted(b))
        assert a == sa and b == sb


def test_dong_ket_qua():
    assert compare_carts(["A", "B"], ["B", "A"]) == "Khớp 2 món"
    assert compare_carts(["A", "A"], ["A", "B"]) == "Lệch món: cần đồng bộ lại"
    assert compare_carts(["A"], []) == "Lệch số món: ứng dụng 1, web 0"
    assert compare_carts([], []) == "Khớp 0 món"


def test_3000_mon_gan_xep_theo_ma():
    a = ["SKU%05d" % k for k in range(3000)]
    b = a[:]
    b[10], b[11] = b[11], b[10]
    start = time.perf_counter()
    for _ in range(20):
        line = compare_carts(a, b)
    assert time.perf_counter() - start < 1, "giải pháp dùng cho đối soát quá chậm"
    assert line == "Khớp 3000 món"
