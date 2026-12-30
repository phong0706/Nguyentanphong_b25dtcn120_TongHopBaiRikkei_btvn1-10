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
from ghep_phu_kien import make_catalog, exact_pair, closest_pair, add_item


def best_total(catalog, budget):
    best = None
    for i in range(len(catalog)):
        for j in range(i + 1, len(catalog)):
            t = catalog[i][0] + catalog[j][0]
            if t <= budget and (best is None or t > best):
                best = t
    return best


def has_exact(catalog, budget):
    return any(catalog[i][0] + catalog[j][0] == budget for i in range(len(catalog)) for j in range(i + 1, len(catalog)))


def check_exact():
    c = make_catalog()
    copy = list(c)
    pair, steps = exact_pair(c, 800000)
    assert pair == (c[1], c[6]) and steps == 3, "800.000đ: Ốp lưng + Sạc dự phòng sau 3 bước"
    assert exact_pair(c, 500000) == ((c[2], c[3]), 7), "hai món cùng giá 250.000đ là một cặp hợp lệ"
    pair, steps = exact_pair(c, 180000)
    assert pair is None and steps == 7, "chỉ có một món 90.000đ: không ghép một món với chính nó; đi hết 7 bước"
    assert exact_pair(c, 5000000) == (None, 7) and exact_pair([], 100000) == (None, 0) and exact_pair(c[:1], 180000) == (None, 0)
    assert c == copy
    src = body_of(exact_pair) + body_of(closest_pair)
    assert "for " not in src and " in " not in src, "hai hàm ghép dùng hai con trỏ với một vòng while, không dùng for, in"
    rng = random.Random(22)
    for _ in range(300):
        cat = sorted((rng.randint(1, 12) * 50000, "FS%03d" % k, "x") for k in range(rng.randint(0, 9)))
        b = rng.randint(2, 24) * 50000
        pair, steps = exact_pair(cat, b)
        assert steps <= max(len(cat) - 1, 0)
        if has_exact(cat, b):
            assert pair is not None and pair[0] is not pair[1] and pair[0][0] + pair[1][0] == b and pair[0] <= pair[1], (cat, b)
        else:
            assert pair is None, (cat, b)


def check_closest_add():
    c = make_catalog()
    assert closest_pair(c, 1000000) == (c[0], c[7]), "1.000.000đ: tổng lớn nhất không vượt là 980.000đ"
    assert closest_pair(c, 240000) == (c[0], c[1]) and closest_pair(c, 239999) is None and closest_pair([], 500000) is None
    assert closest_pair(c, 50000000) == (c[6], c[7])
    rng = random.Random(23)
    for _ in range(300):
        cat = sorted((rng.randint(1, 12) * 50000, "FS%03d" % k, "x") for k in range(rng.randint(0, 9)))
        b = rng.randint(1, 26) * 50000 + rng.choice([0, 10000])
        want = best_total(cat, b)
        got = closest_pair(cat, b)
        if want is None:
            assert got is None, (cat, b)
        else:
            assert got is not None and got[0] is not got[1] and got[0][0] + got[1][0] == want, (cat, b)
    codes = {r[1] for r in c}
    assert add_item(c, codes, "250.000", " fs208 ", " Bút cảm ứng ") == ((250000, "FS208", "Bút cảm ứng"), 3)
    assert [r[1] for r in c[2:5]] == ["FS207", "FS208", "FS209"] and "FS208" in codes and c == sorted(c)
    assert add_item(c, codes, "1000", "FS210", "Dây buộc")[1] == 0 and add_item(c, codes, "2.000.000", "FS211", "Loa")[1] == 10
    raises(ValueError, "Mã phụ kiện đã có: FS201", lambda: add_item(c, codes, "100000", "fs201", "x"))
    raises(ValueError, "Mã phụ kiện đã có: FS208", lambda: add_item(c, codes, "100000", "FS208", "x"))
    raises(ValueError, "Mã phụ kiện phải có dạng FS và 3 chữ số", lambda: add_item(c, codes, "100000", "FS20", "x"))
    raises(ValueError, "Tên phụ kiện phải có từ 1 đến 40 ký tự", lambda: add_item(c, codes, "100000", "FS212", " "))
    raises(ValueError, "Số tiền phải là số nguyên từ 1000 đến 50000000", lambda: add_item(c, codes, "abc", "FS212", "x"))
    assert len(c) == 11 and c == sorted(c), "dữ liệu sai thì không thêm"


def check_big():
    cat = [(1000 + 3 * k, "FS%06d" % k, "x") for k in range(300000)]
    pair, steps = run_limited(lambda: exact_pair(cat, 2000), 2, "300.000 phụ kiện phải xong trong 2 giây")
    assert pair is None and steps == 299999
    got = run_limited(lambda: closest_pair(cat, 1000 + 3 * 299999 + 1000 + 3 * 299998 + 1), 2, "quá 2 giây")
    assert got == (cat[299998], cat[299999])


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        '8. FS205 | Tai nghe không dây | 890.000đ',
        'Có 8 phụ kiện',
        '800.000đ: FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ), 3 bước',
        '500.000đ: FS207 Cáp sạc nhanh (250.000đ) + FS209 Giá đỡ điện thoại (250.000đ), 7 bước',
        '180.000đ: không có hai món nào vừa đúng, 7 bước',
        '1.000.000đ: FS204 Dán màn hình (90.000đ) + FS205 Tai nghe không dây (890.000đ), còn dư 20.000đ',
        '200.000đ: không đủ mua hai món',
        'Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000',
        'Đã thêm FS208 ở vị trí 4',
        '340.000đ: FS204 Dán màn hình (90.000đ) + FS209 Giá đỡ điện thoại (250.000đ), 5 bước',
        'Lỗi: Mã phụ kiện đã có: FS201',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        'Danh mục có 9 phụ kiện. Tạm biệt!',
    ])


CHECKS = [
    ("Ghép vừa đúng ngân sách bằng hai con trỏ: số bước, cùng giá, không ghép với chính nó", check_exact),
    ("Ghép sát ngân sách nhất, thêm phụ kiện đúng chỗ", check_closest_add),
    ("Danh mục 300.000 phụ kiện trong 2 giây", check_big),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '2',
    '800000',
    '2',
    '500.000',
    '2',
    '180000',
    '3',
    '1000000',
    '3',
    '200000',
    '3',
    'abc',
    '4',
    '250000',
    'fs208',
    'Bút cảm ứng',
    '2',
    '340000',
    '4',
    '100000',
    'FS201',
    'Trùng mã',
    '6',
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
