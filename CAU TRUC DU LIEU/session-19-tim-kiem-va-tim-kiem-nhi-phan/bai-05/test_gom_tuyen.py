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
from gom_tuyen import find_route

ROUTES = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]


def test_kich_ban_cua_de():
    got = run_limited(lambda: [find_route(ROUTES, r) for r in ["Q1-07", "BT-02", "Q1-01", "TD-11", "Q2-04", "AA-00"]],
                      2, "hàm không dừng")
    assert got == [2, 0, 1, 5, None, None]


def test_hai_tuyen():
    assert run_limited(lambda: find_route(["Q1-01", "Q1-07"], "Q1-07"), 2, "treo khi tìm phần tử thứ hai") == 1
    assert run_limited(lambda: find_route(["Q1-01", "Q1-07"], "Q1-01"), 2, "treo khi tìm phần tử đầu") == 0


def test_mot_tuyen_va_rong():
    assert run_limited(lambda: find_route(["Q1-01"], "AA-00"), 2, "treo khi tìm số nhỏ hơn") is None
    assert run_limited(lambda: find_route(["Q1-01"], "ZZ-99"), 2, "treo khi tìm số lớn hơn") is None
    assert run_limited(lambda: find_route([], "Q1-01"), 2, "treo với list rỗng") is None


def test_500_tuyen_ngau_nhien():
    rng = random.Random(19)
    routes = sorted({"%s-%02d" % (rng.choice(["BT", "Q1", "Q3", "Q7", "TD", "TB", "GV"]), rng.randint(0, 99)) for _ in range(500)})

    def all_queries():
        found = [find_route(routes, r) for r in routes]
        missing = [find_route(routes, "%s-%02d" % (p, k)) for p in ["AA", "Q1", "ZZ"] for k in range(100) if "%s-%02d" % (p, k) not in routes]
        return found, missing
    found, missing = run_limited(all_queries, 5, "hàm không dừng với một số mã tuyến")
    assert found == list(range(len(routes)))
    assert all(m is None for m in missing)
