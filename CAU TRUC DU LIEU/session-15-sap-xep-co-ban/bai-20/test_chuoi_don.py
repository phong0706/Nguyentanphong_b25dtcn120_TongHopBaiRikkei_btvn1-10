import random
import time
from chuoi_don import OrderChain


def build(pairs):
    chain = OrderChain()
    for code, minutes in pairs:
        chain.add(code, minutes)
    return chain


def nodes(chain):
    out, cur = [], chain.head
    while cur is not None:
        out.append(cur)
        cur = cur.next
    return out


def test_xep_dung_va_giu_thu_tu_cung_phut():
    chain = build([("A", 30), ("B", 10), ("C", 45), ("D", 10), ("E", 20)])
    chain.sort_by_time()
    assert chain.lines() == ["B (10 phút)", "D (10 phút)", "E (20 phút)", "A (30 phút)", "C (45 phút)"]


def test_khong_tao_nut_moi():
    chain = build([("A", 3), ("B", 1), ("C", 2)])
    before = {id(x) for x in nodes(chain)}
    chain.sort_by_time()
    assert {id(x) for x in nodes(chain)} == before and chain.size == 3


def test_tail_dung_sau_khi_xep():
    chain = build([("A", 30), ("B", 50), ("C", 10)])
    chain.sort_by_time()
    assert chain.tail.code == "B" and chain.tail.next is None
    chain.add("D", 5)
    assert chain.lines()[-1] == "D (5 phút)"
    chain.sort_by_time()
    assert chain.lines()[0] == "D (5 phút)" and chain.tail.code == "B"


def test_rong_mot_nut_va_so_phep_so_sanh():
    empty = OrderChain()
    assert empty.sort_by_time() == 0 and empty.head is None and empty.tail is None
    one = build([("A", 1)])
    assert one.sort_by_time() == 0 and one.tail is one.head
    done = build([("A", 1), ("B", 2), ("C", 3), ("D", 4)])
    assert done.sort_by_time() == 3


def test_ngau_nhien_va_3000_nut_gan_xep():
    rng = random.Random(20)
    for _ in range(200):
        pairs = [("X%d" % k, rng.randint(0, 9)) for k in range(rng.randint(0, 12))]
        chain = build(pairs)
        chain.sort_by_time()
        expected = sorted(pairs, key=lambda p: p[1])
        assert chain.lines() == ["%s (%d phút)" % p for p in expected]
    pairs = [("LZ%04d" % k, k) for k in range(3000)] + [("LZ9999", 1500)]
    chain = build(pairs)
    start = time.perf_counter()
    count = chain.sort_by_time()
    assert time.perf_counter() - start < 0.5 and count < 10000, "chuỗi gần xếp xong phải gần O(n)"
