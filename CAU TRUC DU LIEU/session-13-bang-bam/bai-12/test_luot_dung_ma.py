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



from luot_dung_ma import PromoBook


def test_them_ma():
    book = PromoBook()
    assert book.add_code("XANH50", 2) == "Đã thêm mã XANH50 (2 lượt)"
    assert book.add_code(" xanh50", 9) == "Mã đã tồn tại: XANH50"
    assert book.add_code("SANBAY", 0) == "Số lượt không hợp lệ: 0"
    assert book.remaining("XANH50") == 2 and book.remaining("SANBAY") == -1


def test_moi_khach_mot_lan():
    book = PromoBook()
    book.add_code("XANH50", 5)
    assert book.use("KH001", "XANH50") == "Áp dụng XANH50 cho KH001 (còn 4 lượt)"
    assert book.use("kh001 ", "xanh50") == "KH001 đã dùng mã XANH50"
    assert book.remaining("XANH50") == 4


def test_het_luot():
    book = PromoBook()
    book.add_code("XANH50", 1)
    book.use("KH001", "XANH50")
    assert book.use("KH002", "XANH50") == "Mã XANH50 đã hết lượt"
    assert book.remaining("XANH50") == 0


def test_ma_khong_ton_tai_va_khach_dung_nhieu_ma():
    book = PromoBook()
    book.add_code("A", 3)
    book.add_code("B", 3)
    assert book.use("KH1", "C") == "Mã không tồn tại: C"
    assert book.use("KH1", "A").startswith("Áp dụng A") and book.use("KH1", "B").startswith("Áp dụng B")


def test_khach_da_dung_bao_truoc_het_luot():
    book = PromoBook()
    book.add_code("A", 1)
    book.use("KH1", "A")
    assert book.use("KH1", "A") == "KH1 đã dùng mã A"


def test_100000_luot():
    def work():
        book = PromoBook()
        book.add_code("TET", 60000)
        results = [book.use("KH%06d" % (i % 80000), "TET") for i in range(100000)]
        return book, results
    book, results = run_limited(work, 2, "100.000 lượt dùng mã phải xong trong 2 giây")
    assert book.remaining("TET") == 0
    assert sum(1 for r in results if r.startswith("Áp dụng")) == 60000
    assert results[-1] == "KH019999 đã dùng mã TET"
