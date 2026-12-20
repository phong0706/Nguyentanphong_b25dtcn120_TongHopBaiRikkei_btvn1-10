import random
import time
from so_len_xe import boarding_report, merge_scans

FRONT = [("21:40:05", "V101"), ("21:41:10", "V104"), ("21:44:00", "V101")]
BACK = [("21:40:05", "V102"), ("21:42:30", "V909"), ("21:43:00", "V105")]
COND = [("21:41:10", "V103")]
MANIFEST = ["V101", "V102", "V103", "V104", "V105", "V106"]


def test_tron_cung_thoi_diem_theo_thu_tu_may():
    assert [t for _, t in merge_scans([FRONT, BACK, COND])] == ["V101", "V102", "V104", "V103", "V909", "V105", "V101"]


def test_bao_cao_kich_ban():
    assert boarding_report([FRONT, BACK, COND], MANIFEST) == [
        "Lên xe: 5/6", "Thứ tự lên xe: V101, V102, V104, V103, V105", "Chưa lên xe: V106",
        "Quét lặp: 1 lần", "Vé không thuộc chuyến: V909"]


def test_bien():
    assert boarding_report([], ["V201"]) == ["Lên xe: 0/1", "Chưa lên xe: V201"]
    assert boarding_report([[], []], []) == ["Lên xe: 0/0"]
    assert merge_scans([]) == [] and merge_scans([[("1", "A")]]) == [("1", "A")]


def test_khong_sua_va_ngau_nhien():
    rng = random.Random(17)
    for _ in range(50):
        data = [sorted(("%02d" % rng.randint(0, 20), "V%d%d" % (s, k)) for k in range(rng.randint(0, 5))) for s in range(rng.randint(0, 6))]
        copy = [list(s) for s in data]
        expected = sorted([(x, s) for s, src in enumerate(data) for x in src], key=lambda p: (p[0][0], p[1]))
        assert merge_scans(data) == [x for x, _ in expected] and data == copy


def test_64_may_quet_trong_2_giay():
    rng = random.Random(9)
    data = [sorted(("%05d" % rng.randint(0, 86399), "V%06d" % rng.randint(0, 99999)) for _ in range(3000)) for _ in range(64)]
    manifest = ["V%06d" % k for k in range(100000)]
    start = time.perf_counter()
    lines = boarding_report(data, manifest)
    assert time.perf_counter() - start < 2, "quá chậm"
    assert lines[0].startswith("Lên xe: ")
