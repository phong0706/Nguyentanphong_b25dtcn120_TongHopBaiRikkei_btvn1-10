from tra_cuu_chuyen import TripLedger, fare_message


def ledger_of(pairs):
    ledger = TripLedger()
    for code, fare in pairs:
        ledger.put(code, fare)
    return ledger


def test_tra_cap_dau_o():
    assert ledger_of([("CX0002", 48000)]).get("CX0002") == 48000


def test_tra_cap_sau_trong_cung_o():
    ledger = ledger_of([("CX0001", 125000), ("CX0009", 0), ("CX0017", 230000)])
    assert ledger._index("CX0001") == ledger._index("CX0009")
    assert ledger.get("CX0009") == 0
    assert ledger.get("CX0001") == 125000


def test_default():
    ledger = ledger_of([("CX0001", 125000)])
    assert ledger.get("CX0099", -1) == -1
    assert ledger.get("CX0099") is None
    assert TripLedger().get("CX0001", "trống") == "trống"


def test_thong_bao_chuyen_mien_phi():
    ledger = ledger_of([("CX0001", 125000), ("CX0009", 0)])
    assert fare_message(ledger, "CX0009") == "Chuyến CX0009: 0đ"
    assert fare_message(ledger, "CX0001") == "Chuyến CX0001: 125.000đ"
    assert fare_message(ledger, "CX0099") == "Không tìm thấy chuyến CX0099"


def test_nhieu_chuyen():
    ledger = ledger_of([("CX%05d" % i, i * 1000) for i in range(3000)])
    assert all(ledger.get("CX%05d" % i) == i * 1000 for i in range(3000))
