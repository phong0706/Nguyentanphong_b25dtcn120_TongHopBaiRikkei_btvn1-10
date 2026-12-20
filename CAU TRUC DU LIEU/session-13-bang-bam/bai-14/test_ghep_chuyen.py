import threading as _threading

_threading.stack_size(64 * 1024 * 1024)


def run_limited(task, seconds, message):
    """Chạy task tối đa seconds giây; quá giờ thì test thất bại với lời nhắn message."""
    box, errors = [], []

    def target():
        try:
            box.append(task())
        except BaseException as error:
            errors.append(error)

    worker = _threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(seconds)
    if errors:
        raise errors[0]
    assert box, message
    return box[0]



import random
from ghep_chuyen import match_v1, match_v2, match_lines

REQ = [("KH01", "Mỹ Đình", "Nội Bài"), ("KH02", "Hoàn Kiếm", "Nội Bài"), ("KH03", "mỹ đình ", "nội bài"),
       ("KH04", "Nội Bài", "Mỹ Đình"), ("KH05", "Hoàn Kiếm", "Nội Bài"), ("KH06", "Mỹ Đình", "Nội Bài"),
       ("KH06", "Mỹ Đình", "Nội Bài"), ("KH07", "Cầu Giấy", "Hà Đông")]


def test_vi_du():
    for f in (match_v1, match_v2):
        assert f(REQ) == ([("KH01", "KH03"), ("KH02", "KH05")], ["KH04", "KH06", "KH07"])


def test_chieu_nguoc_khong_ghep():
    for f in (match_v1, match_v2):
        assert f([("A", "X", "Y"), ("B", "Y", "X")]) == ([], ["A", "B"])


def test_khong_tu_ghep_va_rong():
    for f in (match_v1, match_v2):
        assert f([("A", "X", "Y"), ("A", "x", "y ")]) == ([], ["A"])
        assert f([]) == ([], [])


def test_hai_giai_phap_cung_ket_qua():
    rng = random.Random(14)
    for _ in range(200):
        data = [(rng.choice("ABCDE"), rng.choice(["X", "y", " Z"]), rng.choice(["X", "Y", "z "])) for _ in range(rng.randint(0, 15))]
        assert match_v1(data) == match_v2(data)


def test_dong_hien_thi():
    assert match_lines(REQ) == ["Ghép KH01 + KH03", "Ghép KH02 + KH05", "Còn chờ: KH04, KH06, KH07"]
    assert match_lines([]) == ["Còn chờ: không có"]


def test_100000_yeu_cau():
    data = [("KH%06d" % i, "P%d" % (i % 50000), "D") for i in range(50000)] * 1 + \
           [("KM%06d" % i, "P%d" % i, "D") for i in range(50000)]
    lines = run_limited(lambda: match_lines(data), 1, "100.000 yêu cầu phải ghép xong trong 1 giây")
    assert len(lines) == 50001 and lines[-1] == "Còn chờ: không có"
