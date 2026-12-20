import random
import time
from bo_loc import check_criteria, sort_products

P = [{"code": "A", "price": 2, "rating": 4.0, "sold": 5}, {"code": "B", "price": 1, "rating": 4.5, "sold": 9},
     {"code": "C", "price": 2, "rating": 4.5, "sold": 1}, {"code": "D", "price": 1, "rating": 4.5, "sold": 30}]


def test_tieu_chi():
    assert check_criteria([" Giá tăng", "bán chạy", "giá tăng"]) == (["giá tăng", "bán chạy"], None)
    assert check_criteria(["giá tăng", "mới nhất"]) == ([], "Tiêu chí không hợp lệ: mới nhất")
    assert check_criteria([]) == ([], None)


def test_nhieu_tieu_chi():
    assert sort_products(P, ["giá tăng", "đánh giá giảm"]) == ["B", "D", "C", "A"]
    assert sort_products(P, ["giá tăng", "đánh giá giảm", "bán chạy"]) == ["D", "B", "C", "A"]
    assert sort_products(P, ["giá giảm", "bán chạy"]) == ["A", "C", "D", "B"]


def test_khong_tieu_chi_va_bang_nhau_theo_ma():
    assert sort_products(P, []) == ["A", "B", "C", "D"]
    twins = [{"code": "Z", "price": 1, "rating": 4, "sold": 1}, {"code": "Y", "price": 1, "rating": 4, "sold": 1}]
    assert sort_products(twins, ["giá tăng"]) == ["Y", "Z"]


def test_thieu_truong_tieu_chi_sai_khong_sua():
    data = P + [{"code": "E", "price": 3, "rating": 5.0}]
    snapshot = [dict(p) for p in data]
    assert sort_products(data, ["giá tăng"])[-1] == "Bỏ qua E: thiếu trường sold"
    assert sort_products(data, ["rẻ nhất"]) == ["Tiêu chí không hợp lệ: rẻ nhất"]
    assert data == snapshot


def test_2000_san_pham():
    rng = random.Random(17)
    data = [{"code": "SP%04d" % k, "price": rng.randint(1, 50) * 10, "rating": rng.randint(30, 50) / 10,
             "sold": rng.randint(0, 999)} for k in range(2000)]
    start = time.perf_counter()
    out = sort_products(data, ["giá tăng", "đánh giá giảm", "bán chạy"])
    assert time.perf_counter() - start < 4, "quá chậm"
    expected = [p["code"] for p in sorted(data, key=lambda p: (p["price"], -p["rating"], -p["sold"], p["code"]))]
    assert out == expected
