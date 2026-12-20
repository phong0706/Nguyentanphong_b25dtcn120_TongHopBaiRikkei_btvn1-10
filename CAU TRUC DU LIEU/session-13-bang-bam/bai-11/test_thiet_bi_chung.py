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
from thiet_bi_chung import shared_devices, suspicious_accounts, alert_lines

LOGINS = [("KH001", "dev-a1"), ("KH002", "DEV-B7"), ("KH003", "DEV-A1"), ("KH001", "DEV-A1"),
          ("KH004", "DEV-A1 "), ("KH005", "DEV-C3"), ("KH002", "DEV-C3"), ("kh006", "DEV-B7"), ("KH005", "DEV-B7")]


def test_thiet_bi_dung_chung():
    assert shared_devices(LOGINS, 3) == {"DEV-A1": ["KH001", "KH003", "KH004"], "DEV-B7": ["KH002", "KH006", "KH005"]}


def test_dang_nhap_lai_tinh_mot():
    assert shared_devices([("KH1", "D"), ("KH1", "D"), ("KH1", "d "), ("KH2", "D")], 3) == {}


def test_tai_khoan_dang_ngo():
    assert suspicious_accounts(LOGINS, 2) == ["KH001", "KH003", "KH004", "KH002", "KH006", "KH005"]
    assert suspicious_accounts([], 2) == []


def test_nguong_sai():
    for bad in (1, 0, -3):
        with pytest.raises(ValueError, match="Ngưỡng phải từ 2 trở lên"):
            shared_devices(LOGINS, bad)


def test_dong_canh_bao():
    assert alert_lines(LOGINS, 3)[0] == "Thiết bị DEV-A1: 3 tài khoản (KH001, KH003, KH004)"
    assert alert_lines(LOGINS, 9) == ["Không có thiết bị đáng ngờ"]


def test_du_lieu_lon():
    logins = [("KH%06d" % i, "DEV%05d" % (i % 50000)) for i in range(200000)] * 2
    result = run_limited(lambda: shared_devices(logins, 4), 3, "400.000 lượt đăng nhập phải xong trong 3 giây")
    assert len(result) == 50000 and result["DEV00007"] == ["KH000007", "KH050007", "KH100007", "KH150007"]
