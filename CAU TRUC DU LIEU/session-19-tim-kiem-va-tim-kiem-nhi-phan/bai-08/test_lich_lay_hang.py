import random
from bisect import bisect_right
from lich_lay_hang import upper_position, book

SLOTS = [("08:00", "GH101"), ("08:30", "GH102"), ("09:00", "GH103"), ("09:00", "GH104"), ("10:30", "GH105")]


def test_kich_ban_cua_de():
    slots = list(SLOTS)
    got = [book(slots, t, c) for t, c in [("09:00", "GH106"), ("07:30", "GH107"), ("11:00", "GH108"), ("10:30", "GH109")]]
    assert got == [4, 0, 7, 7]
    assert [c for _, c in slots] == ["GH107", "GH101", "GH102", "GH103", "GH104", "GH106", "GH105", "GH109", "GH108"]


def test_upper_position_bien():
    times = [s[0] for s in SLOTS]
    assert upper_position(times, "09:00") == 4
    assert upper_position(times, "10:30") == 5
    assert upper_position(times, "07:00") == 0
    assert upper_position([], "09:00") == 0
    assert upper_position(["09:00"], "09:00") == 1


def test_lich_rong_va_mot_don():
    slots = []
    assert book(slots, "09:00", "A") == 0
    assert book(slots, "09:00", "B") == 1
    assert [c for _, c in slots] == ["A", "B"]


def test_ngau_nhien_so_voi_bisect_right():
    rng = random.Random(19)
    for _ in range(300):
        times = sorted("%02d:%02d" % (rng.randint(7, 11), rng.choice((0, 30))) for _ in range(rng.randint(0, 12)))
        t = "%02d:%02d" % (rng.randint(6, 12), rng.choice((0, 30)))
        assert upper_position(times, t) == bisect_right(times, t)
