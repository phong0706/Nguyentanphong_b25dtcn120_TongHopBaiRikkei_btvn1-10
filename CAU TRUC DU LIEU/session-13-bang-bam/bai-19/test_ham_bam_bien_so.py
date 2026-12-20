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



import pytest
from ham_bam_bien_so import ChainedTable, compare_lines, hash_31, hash_sum, hash_prefix


def test_them_tra_chuan_hoa():
    t = ChainedTable(8, hash_31)
    t.put("51F12345", "XE1001")
    t.put(" 51f12345 ", "XE1002")
    assert t.get("51F12345") == "XE1002" and t.get("x", 0) == 0 and t.stats()[0] == 1


def test_thong_ke():
    t = ChainedTable(1, hash_31)
    for k in ("A", "B", "C"):
        t.put(k, 1)
    assert t.stats() == (3, 1, 3, 2.0)
    assert ChainedTable(4, hash_31).stats() == (0, 0, 0, 0)


def test_ham_bam_kem():
    t = ChainedTable(256, hash_sum)
    for k in ("29A12345", "29A54321", "29A13254"):
        t.put(k, 1)
    assert t.stats()[2] == 3
    t = ChainedTable(256, hash_31)
    for k in ("29A12345", "29A54321", "29A13254"):
        t.put(k, 1)
    assert t.stats()[2] == 1


def test_so_o_sai():
    with pytest.raises(ValueError, match="Số ô phải từ 1 trở lên"):
        ChainedTable(0, hash_31)


def test_so_sanh():
    lines = compare_lines(["29A%05d" % i for i in range(500)], 512)
    assert lines[0].startswith("hash_sum: 500 xe") and lines[2].startswith("hash_prefix: 500 xe, 1/512 ô dùng, dài nhất 500")


def test_100000_bien_so():
    plates = ["%02dA%05d" % (i % 90 + 10, i) for i in range(100000)]
    def work():
        t = ChainedTable(131072, hash_31)
        for p in plates:
            t.put(p, 1)
        return t.stats()
    stats = run_limited(work, 3, "100.000 biển số phải xong trong 3 giây")
    assert stats[0] == 100000 and stats[2] <= 12
