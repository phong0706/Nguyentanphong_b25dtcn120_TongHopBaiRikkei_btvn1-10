from bang_khu_vuc import ZoneTable


def test_them_va_tra():
    zones = ZoneTable()
    zones.put("HN-BD", 12)
    zones.put("HN-CG", 8)
    assert zones.get("HN-BD") == 12 and zones.get("HN-CG") == 8


def test_dem_khu_vuc():
    zones = ZoneTable()
    for code in ("HN-BD", "HN-CG", "HN-HK"):
        zones.put(code, 1)
    assert zones.size() == 3


def test_khu_vuc_khong_co():
    zones = ZoneTable()
    zones.put("HN-BD", 12)
    assert zones.get("HN-XX") is None
