import random
from tien_luu_tru import build_prefix, stay_total, report

NIGHTLY = [800, 800, 950, 1200, 1200, 800, 750]


def test_kich_ban_cua_de():
    assert report(NIGHTLY, 2, 5) == "Nhận 2, trả 5: 3 đêm, 3350 nghìn đồng"
    assert report(NIGHTLY, 5, 6) == "Nhận 5, trả 6: 1 đêm, 800 nghìn đồng"
    assert report(NIGHTLY, 0, 1) == "Nhận 0, trả 1: 1 đêm, 800 nghìn đồng"
    assert report(NIGHTLY, 0, 7) == "Nhận 0, trả 7: 7 đêm, 6500 nghìn đồng"


def test_mang_cong_don():
    assert build_prefix(NIGHTLY) == [0, 800, 1600, 2550, 3750, 4950, 5750, 6500]
    assert build_prefix([]) == [0]
    assert build_prefix([500]) == [0, 500]


def test_moi_ky_luu_tru_cua_tuan():
    prefix = build_prefix(NIGHTLY)
    for checkin in range(7):
        for checkout in range(checkin + 1, 8):
            assert stay_total(prefix, checkin, checkout) == sum(NIGHTLY[checkin:checkout])


def test_dem_cuoi_thang_va_ca_thang():
    prefix = build_prefix(NIGHTLY)
    assert stay_total(prefix, 6, 7) == 750
    assert stay_total(prefix, 0, 7) == 6500


def test_365_dem_ngau_nhien():
    rng = random.Random(21)
    nightly = [rng.choice([650, 800, 950, 1200, 1500]) for _ in range(365)]
    prefix = build_prefix(nightly)
    assert len(prefix) == 366 and prefix[0] == 0
    for _ in range(2000):
        checkin = rng.randint(0, 364)
        checkout = rng.randint(checkin + 1, 365)
        assert stay_total(prefix, checkin, checkout) == sum(nightly[checkin:checkout])
