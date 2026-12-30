import random
import time as clock
from hang_cho_giao import add, cancel, pop_due


def test_kich_ban_cua_de():
    q = []
    got = [add(q, t, c) for t, c in [("09:00", "GH205"), ("08:30", "GH201"), ("09:00", "GH203"), ("10:15", "GH209"), ("09:00", "GH203")]]
    assert got == [0, 0, 1, 3, "Đơn đã có trong hàng chờ: GH203"]
    assert q == [("08:30", "GH201"), ("09:00", "GH203"), ("09:00", "GH205"), ("10:15", "GH209")]
    assert [cancel(q, "09:00", "GH205"), cancel(q, "09:00", "GH205"), cancel(q, "10:00", "GH209")] == [True, False, False]
    assert pop_due(q, "09:00") == ["GH201"]
    assert pop_due(q, "09:01") == ["GH203"]
    assert q == [("10:15", "GH209")]


def test_cung_gio_xep_theo_ma():
    q = []
    for c in ["GH9", "GH1", "GH5"]:
        add(q, "09:00", c)
    assert [c for _, c in q] == ["GH1", "GH5", "GH9"]


def test_huy_bien():
    q = [("08:00", "A"), ("09:00", "B")]
    assert cancel(q, "07:00", "A") is False and cancel(q, "10:00", "Z") is False
    assert cancel([], "08:00", "A") is False
    assert cancel(q, "09:00", "B") is True and q == [("08:00", "A")]


def test_pop_due_bien():
    q = [("08:00", "A"), ("09:00", "B")]
    assert pop_due(q, "07:00") == [] and len(q) == 2
    assert pop_due(q, "23:59") == ["A", "B"] and q == []
    assert pop_due(q, "09:00") == []


def test_ngau_nhien_50000_thao_tac():
    rng = random.Random(19)
    q, model = [], set()
    start = clock.perf_counter()
    for k in range(50000):
        t = "%02d:%02d" % (rng.randint(7, 20), rng.choice((0, 15, 30, 45)))
        c = "GH%04d" % rng.randint(0, 3000)
        if rng.random() < 0.7:
            r = add(q, t, c)
            assert (r == "Đơn đã có trong hàng chờ: " + c) == ((t, c) in model)
            model.add((t, c))
        else:
            assert cancel(q, t, c) == ((t, c) in model)
            model.discard((t, c))
    assert clock.perf_counter() - start < 2, "quá chậm"
    assert q == sorted(model)
