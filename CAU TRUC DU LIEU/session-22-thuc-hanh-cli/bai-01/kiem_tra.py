"""Tự kiểm tra bài làm. Chạy trong thư mục của bài: python kiem_tra.py

Các mục đầu kiểm tra hàm nghiệp vụ; mục cuối chạy main.py, tự gõ lần lượt các phím trong KEYS
(cuối tệp) và kiểm tra các dòng thông báo bắt buộc xuất hiện đúng thứ tự. Không sửa tệp này.
"""
import os as _os
import subprocess as _sp
import sys as _sys
import threading as _threading


def run_limited(task, seconds, message):
    """Chạy task tối đa seconds giây; quá giờ thì mục kiểm tra CHƯA ĐẠT với lời nhắn message."""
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


def run_cli(seconds=10):
    """Chạy python main.py, tự gõ các phím trong KEYS (mỗi dòng một lần Enter); trả về toàn bộ chữ in ra."""
    keys = "\n".join(KEYS) + "\n"
    env = dict(_os.environ, PYTHONIOENCODING="utf-8")
    try:
        r = _sp.run([_sys.executable, "main.py"], input=keys, capture_output=True, text=True,
                    encoding="utf-8", timeout=seconds, env=env)
    except _sp.TimeoutExpired:
        raise AssertionError("main.py không dừng: kiểm tra chức năng Thoát và vòng lặp menu")
    if "NotImplementedError" in r.stderr:
        raise NotImplementedError
    assert "Traceback" not in r.stderr, "main.py dừng vì lỗi: " + r.stderr.strip().split("\n")[-1]
    return r.stdout


def appear_in_order(out, lines):
    """Mỗi dòng trong lines phải xuất hiện trong out, theo đúng thứ tự."""
    pos = 0
    for line in lines:
        k = out.find(line, pos)
        assert k >= 0, f'không thấy "{line}" (hoặc xuất hiện sai thứ tự)'
        pos = k + len(line)


import inspect


def raises(kind, message, task):
    try:
        task()
    except kind as error:
        assert str(error) == message, f'báo "{error}", cần "{message}"'
        return
    raise AssertionError(f'phải báo {kind.__name__}("{message}")')


def body_of(func):
    """Mã của hàm sau docstring (để kiểm tra ràng buộc cách làm)."""
    return inspect.getsource(func).split('"""', 2)[-1]


def no_builtin_sort(module):
    src = open(module.__file__, encoding="utf-8").read().split('"""', 2)[-1]
    assert "sorted(" not in src and ".sort(" not in src, "không dùng sort(), sorted()"


def code_names(source):
    """Các tên (NAME) trong mã, bỏ qua chuỗi và chú thích."""
    import io
    import tokenize
    return [t.string for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type == tokenize.NAME]


def no_bisect(module):
    names = code_names(open(module.__file__, encoding="utf-8").read())
    assert "bisect" not in names and "insort" not in names, "không dùng module bisect (tự viết tìm kiếm nhị phân)"


def no_scan(func, *words):
    src = body_of(func)
    for w in ("for ", "while ", " in ") + words:
        assert w not in src, f"không duyệt cả list ({w.strip()})"

import random
from phieu_qua import make_books, find_pair, find_many, add_book


def brute(books, voucher):
    for i in range(len(books)):
        for j in range(i + 1, len(books)):
            if books[i][2] + books[j][2] == voucher:
                return True
    return False


def valid(books, voucher, pair):
    if not brute(books, voucher):
        return pair is None
    return pair is not None and pair[0] is not pair[1] and pair[0] in books and pair[1] in books \
        and books.index(pair[0]) <= books.index(pair[1]) and pair[0][2] + pair[1][2] == voucher


def check_find():
    books = make_books()
    copy = list(books)
    pair = find_pair(books, 200000)
    assert pair == (books[0], books[3]), "phiếu 200.000đ: FH101 + FH104 (cặp gặp đầu tiên khi duyệt một lượt)"
    assert find_pair(books, 170000) == (books[2], books[4]), "hai cuốn cùng giá 85.000đ là một cặp hợp lệ"
    assert find_pair(books, 240000) is None, "chỉ có một cuốn 120.000đ: không ghép một cuốn với chính nó"
    assert find_pair(books, 90000) is None, "45.000đ chỉ có một cuốn"
    assert find_pair(books, 1000) is None and find_pair([], 200000) is None and find_pair(books[:1], 130000) is None
    assert books == copy, "không sửa list sách"
    rng = random.Random(22)
    for _ in range(300):
        bs = [("FH%03d" % k, "S", rng.randint(2, 20) * 5000) for k in range(rng.randint(0, 9))]
        v = rng.randint(4, 40) * 5000
        assert valid(bs, v, find_pair(bs, v)), (bs, v)


def check_many_add():
    books = make_books()
    res = find_many(books, " 200.000 ; 240000;;100000 ")
    assert [v for v, _ in res] == [200000, 240000, 100000]
    assert res[0][1] == (books[0], books[3]) and res[1][1] is None and res[2][1] is None
    raises(ValueError, "Chưa nhập phiếu nào", lambda: find_many(books, " ; "))
    raises(ValueError, "Phiếu thứ 2: Số tiền phải là số nguyên từ 1000 đến 5000000", lambda: find_many(books, "200000; abc"))
    codes = {b[0] for b in books}
    assert add_book(books, codes, " fh109 ", " Chí Phèo ", "120.000") == ("FH109", "Chí Phèo", 120000)
    assert books[-1][0] == "FH109" and "FH109" in codes and len(books) == 9
    assert find_pair(books, 240000) == (books[1], books[8]), "sách mới thêm phải được tính"
    raises(ValueError, "Mã sách đã có: FH101", lambda: add_book(books, codes, "fh101", "x", "50000"))
    raises(ValueError, "Mã sách đã có: FH109", lambda: add_book(books, codes, "FH109", "x", "50000"))
    raises(ValueError, "Mã sách phải có dạng FH và 3 chữ số", lambda: add_book(books, codes, "FH12", "x", "50000"))
    raises(ValueError, "Tên sách phải có từ 1 đến 40 ký tự", lambda: add_book(books, codes, "FH110", "  ", "50000"))
    raises(ValueError, "Số tiền phải là số nguyên từ 1000 đến 5000000", lambda: add_book(books, codes, "FH110", "x", "500"))
    assert len(books) == 9 and "FH110" not in codes, "dữ liệu sai thì không thêm"


def check_big():
    books = [("FH%06d" % k, "S", 1000 + 2 * k) for k in range(200000)]
    assert run_limited(lambda: find_pair(books, 1001), 2, "200.000 cuốn phải xong trong 2 giây: chỉ duyệt một lượt, tra bằng từ điển") is None
    pair = run_limited(lambda: find_pair(books, 1000 + 2 * 199998 + 1000 + 2 * 199999), 2, "200.000 cuốn phải xong trong 2 giây")
    assert pair == (books[199998], books[199999])


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        '8. FH108 | Lão Hạc | 115.000đ',
        'Có 8 cuốn',
        'Phiếu 200.000đ: FH101 Dế Mèn phiêu lưu ký + FH104 Đất rừng phương Nam',
        'Phiếu 170.000đ: FH103 Số đỏ + FH105 Truyện Kiều',
        'Phiếu 240.000đ: không có hai cuốn nào vừa đúng',
        'Lỗi: Số tiền phải là số nguyên từ 1000 đến 5000000',
        'Phiếu 200.000đ: FH101 Dế Mèn phiêu lưu ký + FH104 Đất rừng phương Nam',
        'Phiếu 90.000đ: không có hai cuốn nào vừa đúng',
        'Phiếu 100.000đ: không có hai cuốn nào vừa đúng',
        'Lỗi: Phiếu thứ 2: Số tiền phải là số nguyên từ 1000 đến 5000000',
        'Lỗi: Chưa nhập phiếu nào',
        'Đã thêm FH109 | Chí Phèo | 120.000đ',
        'Phiếu 240.000đ: FH102 Tuổi thơ dữ dội + FH109 Chí Phèo',
        'Lỗi: Mã sách đã có: FH101',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        'Kho có 9 cuốn. Tạm biệt!',
    ])


CHECKS = [
    ("Tìm hai cuốn: cùng giá, không ghép một cuốn với chính nó, không có cặp, kho rỗng", check_find),
    ("Tìm cho nhiều phiếu, thêm sách và kiểm tra dữ liệu", check_many_add),
    ("Kho 200.000 cuốn trong 2 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '200000',
    '2',
    '170.000',
    '2',
    '240000',
    '2',
    'abc',
    '3',
    '200000; 90000; 100000',
    '3',
    '200000; 12',
    '3',
    ';',
    '4',
    'fh109',
    'Chí Phèo',
    '120000',
    '2',
    '240000',
    '4',
    'FH101',
    'Sách trùng',
    '50000',
    '9',
    '5',
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        try:
            check()
            print("ĐẠT      |", name)
            passed += 1
        except NotImplementedError:
            print("CHƯA LÀM |", name)
        except AssertionError as error:
            print("CHƯA ĐẠT |", name, "-", error)
        except Exception as error:
            print("LỖI      |", name, "-", type(error).__name__, error)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
