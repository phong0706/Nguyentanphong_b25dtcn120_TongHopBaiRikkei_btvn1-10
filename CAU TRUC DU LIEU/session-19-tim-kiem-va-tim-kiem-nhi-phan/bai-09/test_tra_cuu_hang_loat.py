import random
import time
from tra_cuu_hang_loat import is_strictly_sorted, find_code, lookup_report

CODES = ["GH10021", "GH10047", "GH10052", "GH10088", "GH10113", "GH10160", "GH10194", "GH10230"]


def test_kich_ban_cua_de():
    assert lookup_report(CODES, ["GH10088", " gh10021 ", "GH10230", "GH10100", "  "]) == [
        "GH10088: vị trí 3, 1 bước", "GH10021: vị trí 0, 3 bước", "GH10230: vị trí 7, 4 bước",
        "GH10100: không có, 3 bước", "(trống): bỏ qua", "Tổng: 4 lượt, 11 bước nhị phân, 21 bước tuần tự"]


def test_list_sai_thu_tu_hoac_trung():
    msg = ["Danh sách mã chưa xếp tăng dần hoặc có mã trùng"]
    assert lookup_report(["GH10047", "GH10021"], ["GH10021"]) == msg
    assert lookup_report(["GH10021", "GH10021"], ["GH10021"]) == msg
    assert is_strictly_sorted([]) and is_strictly_sorted(["GH1"])


def test_list_rong_va_mot_ma():
    assert lookup_report([], ["GH10021"]) == ["GH10021: không có, 0 bước", "Tổng: 1 lượt, 0 bước nhị phân, 0 bước tuần tự"]
    assert find_code(["GH10021"], "GH10021") == (0, 1)
    assert lookup_report(CODES, []) == ["Tổng: 0 lượt, 0 bước nhị phân, 0 bước tuần tự"]


def test_moi_ma_tim_dung_vi_tri():
    for i, c in enumerate(CODES):
        assert find_code(CODES, c)[0] == i


def test_100000_ma_10000_luot_trong_2_giay():
    rng = random.Random(19)
    codes = ["GH%06d" % k for k in sorted(rng.sample(range(10 ** 6), 100000))]
    queries = [rng.choice(codes) if rng.random() < 0.7 else "GH%06d" % rng.randint(0, 10 ** 6 - 1) for _ in range(10000)]
    start = time.perf_counter()
    lines = lookup_report(codes, queries)
    assert time.perf_counter() - start < 2, "quá chậm"
    assert len(lines) == 10001
    assert all(int(line.split(", ")[-1].split()[0]) <= 17 for line in lines[:-1])
