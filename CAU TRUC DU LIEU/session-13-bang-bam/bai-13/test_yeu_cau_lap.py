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
from yeu_cau_lap import first_repeat_v1, first_repeat_v2, repeat_message

REQ = ["KH001>NOIBAI", "KH002>HOANKIEM", "KH003>MYDINH", "kh002>hoankiem ", "KH001>NOIBAI"]


def test_vi_du():
    for f in (first_repeat_v1, first_repeat_v2):
        assert f(REQ) == (2, 4)


def test_khong_lap_rong_mot():
    for f in (first_repeat_v1, first_repeat_v2):
        assert f([]) is None and f(["A"]) is None and f(["A", "B", "C"]) is None


def test_lap_som_nhat_theo_vi_tri_lap():
    for f in (first_repeat_v1, first_repeat_v2):
        assert f(["A", "B", "B", "A"]) == (2, 3)
        assert f(["A", "B", "C", "A", "B"]) == (1, 4)


def test_hai_giai_phap_cung_ket_qua():
    rng = random.Random(13)
    for _ in range(200):
        data = [rng.choice(["a", "B", "c ", "D", "e", "F"]) + str(rng.randint(0, 9)) for _ in range(rng.randint(0, 12))]
        assert first_repeat_v1(data) == first_repeat_v2(data)


def test_thong_bao():
    assert repeat_message(REQ) == "Yêu cầu thứ 4 (KH002>HOANKIEM) lặp lại yêu cầu thứ 2."
    assert repeat_message([]) == "Không có yêu cầu lặp trong 0 yêu cầu."


def test_200000_yeu_cau():
    big = ["KH%06d>Q1" % i for i in range(200000)] + ["kh000123>q1"]
    msg = run_limited(lambda: repeat_message(big), 1, "200.000 yêu cầu phải trả lời trong 1 giây")
    assert msg == "Yêu cầu thứ 200001 (KH000123>Q1) lặp lại yêu cầu thứ 124."
