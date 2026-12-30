import random
import time
from chon_cong_cu_tra import prepare, linear_lookup, binary_lookup, run_batch

RAW = ["GH10088", "gh10021 ", "GH10230", "GH10047", "GH10088", "", "GH10160", "GH10052"]
Q = ["GH10021", "GH10230", " gh10052", "GH10100"]


def test_kich_ban_cua_de():
    assert run_batch(RAW, Q, "tuần tự") == "tuần tự: 3/4 mã có, 16 bước, bỏ 2 mã trùng hoặc rỗng"
    assert run_batch(RAW, Q, "Nhị phân") == "nhị phân: 3/4 mã có, 9 bước, bỏ 2 mã trùng hoặc rỗng"
    assert run_batch(RAW, Q, "tập hợp") == "tập hợp: 3/4 mã có, 4 bước, bỏ 2 mã trùng hoặc rỗng"
    assert run_batch(RAW, Q, "băm") == "Cách tra không hợp lệ: băm"


def test_prepare():
    assert prepare(RAW) == (["GH10021", "GH10047", "GH10052", "GH10088", "GH10160", "GH10230"], 2)
    assert prepare([]) == ([], 0)
    assert prepare(["  ", " "]) == ([], 2)


def test_ba_cach_cung_ket_qua():
    rng = random.Random(19)
    raw = ["GH%05d" % rng.randint(0, 3000) for _ in range(2000)]
    codes, _ = prepare(raw)
    for q in ["GH%05d" % rng.randint(0, 3100) for _ in range(300)]:
        a, sa = linear_lookup(codes, q)
        b, sb = binary_lookup(codes, q)
        assert a == b == (q in set(codes))
        assert sb <= len(codes).bit_length()


def test_bien():
    assert binary_lookup([], "GH1") == (False, 0) and linear_lookup([], "GH1") == (False, 0)
    assert run_batch([], ["GH1"], "nhị phân") == "nhị phân: 0/1 mã có, 0 bước, bỏ 0 mã trùng hoặc rỗng"
    assert run_batch(RAW, [], "tập hợp") == "tập hợp: 0/0 mã có, 0 bước, bỏ 2 mã trùng hoặc rỗng"


def test_200000_ma_20000_luot_trong_2_giay():
    rng = random.Random(19)
    raw = ["GH%07d" % rng.randint(0, 10 ** 7) for _ in range(200000)]
    queries = ["GH%07d" % rng.randint(0, 10 ** 7) for _ in range(20000)]
    for method in ("nhị phân", "tập hợp"):
        start = time.perf_counter()
        line = run_batch(raw, queries, method)
        assert time.perf_counter() - start < 2, method + " quá chậm"
    a = run_batch(raw, queries, "nhị phân").split(":")[1].split(",")[0]
    b = run_batch(raw, queries, "tập hợp").split(":")[1].split(",")[0]
    assert a == b
