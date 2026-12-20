import random
from len_xe import boarding_order


def test_kich_ban_cua_de():
    app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]
    counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]
    assert boarding_order(app, counter) == ["V512", "V108", "V430", "V220", "V601", "V305"]


def test_cung_gio_ve_ung_dung_truoc():
    assert boarding_order([("06:00", "V900")], [("06:00", "V001")]) == ["V900", "V001"]


def test_khong_sua_dau_vao():
    app, counter = [("06:00", "V9")], [("05:00", "V1"), ("07:00", "V2")]
    boarding_order(app, counter)
    assert app == [("06:00", "V9")] and counter == [("05:00", "V1"), ("07:00", "V2")]


def test_quay_con_lai_sau_cung():
    assert boarding_order([("05:00", "V1")], [("06:00", "V2"), ("07:00", "V3")]) == ["V1", "V2", "V3"]


def test_mot_nguon_rong():
    assert boarding_order([], [("06:00", "V2")]) == ["V2"]
    assert boarding_order([("06:00", "V2")], []) == ["V2"]
    assert boarding_order([], []) == []


def test_200_lan_ngau_nhien():
    rng = random.Random(17)
    for _ in range(200):
        app = sorted(("%02d:%02d" % (rng.randint(5, 9), rng.choice((0, 20, 40))), "A%03d" % k) for k in range(rng.randint(0, 6)))
        counter = sorted(("%02d:%02d" % (rng.randint(5, 9), rng.choice((0, 20, 40))), "Q%03d" % k) for k in range(rng.randint(0, 6)))
        expected = [c for t, s, c in sorted([(t, 0, c) for t, c in app] + [(t, 1, c) for t, c in counter])]
        assert boarding_order(list(app), list(counter)) == expected
