import random
import time
from buu_cuc_gan_nhat import nearest, within, assign

POSTS = [(12.0, "Thủ Đức"), (27.5, "Dĩ An"), (31.5, "Biên Hòa"), (60.0, "Trảng Bom"), (95.0, "Dầu Giây")]


def test_kich_ban_cua_de():
    orders = [("GH301", 5.0), ("GH302", 29.5), ("GH303", 31.5), ("GH304", 70.0), ("GH305", 140.0), ("GH306", -3.0)]
    assert assign(POSTS, orders) == ["GH301 -> Thủ Đức (7 km)", "GH302 -> Dĩ An (2 km)", "GH303 -> Biên Hòa (0 km)",
                                     "GH304 -> Trảng Bom (10 km)", "GH305 -> Dầu Giây (45 km)", "GH306 -> km không hợp lệ: -3.0"]


def test_trong_ban_kinh():
    assert within(POSTS, 30.0, 4.0) == ["Dĩ An", "Biên Hòa"]
    assert within(POSTS, 30.0, 1.5) == ["Biên Hòa"]
    assert within(POSTS, 30.0, 2.5) == ["Dĩ An", "Biên Hòa"]
    assert within(POSTS, 30.0, -1) == "Bán kính không hợp lệ: -1"
    assert within([], 30.0, 5) == []


def test_cach_deu_va_bien():
    assert nearest(POSTS, 29.5) == ("Dĩ An", 2.0)
    assert nearest(POSTS, 0.0) == ("Thủ Đức", 12.0)
    assert nearest(POSTS, 500.0) == ("Dầu Giây", 405.0)
    assert nearest([(5.0, "A")], 9.0) == ("A", 4.0)
    assert nearest([], 9.0) is None


def test_khong_sua_dau_vao():
    posts = list(POSTS)
    assign(posts, [("X", 40.0)])
    within(posts, 40.0, 10)
    assert posts == POSTS


def test_ngau_nhien_va_du_lieu_lon():
    rng = random.Random(19)
    for _ in range(300):
        kms = sorted(rng.sample(range(0, 200), rng.randint(1, 10)))
        posts = [(float(k), "B%d" % k) for k in kms]
        x = float(rng.randint(-5, 210))
        best = min(posts, key=lambda p: (abs(p[0] - x), p[0]))
        assert nearest(posts, x) == (best[1], abs(best[0] - x))
    posts = [(k * 0.5, "B%d" % k) for k in range(20000)]
    start = time.perf_counter()
    for _ in range(300):
        nearest(posts, rng.uniform(0, 10000))
    assert time.perf_counter() - start < 2, "quá chậm"
