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

from nhom_bien import GROUPS, make_cases, parse_case, groups_of, missing_groups, remove_case


def check_parse():
    assert parse_case("12 25 25 40 ; 25") == ([12, 25, 25, 40], 25) and parse_case(" ; 20 ") == ([], 20) and parse_case("7;7") == ([7], 7)
    assert parse_case("0 999 ; 0") == ([0, 999], 0)
    for bad in ("12 25 40", "12 25 ; ", "12 ; 25 ; 3", "12 ; 2 5", ""):
        raises(ValueError, "Dòng test có dạng: các giá ; mức giá cần tìm", lambda: parse_case(bad))
    raises(ValueError, "Giá phải là số nguyên từ 0 đến 999: 1000", lambda: parse_case("12 1000 ; 5"))
    raises(ValueError, "Giá phải là số nguyên từ 0 đến 999: -3", lambda: parse_case("12 25 ; -3"))
    raises(ValueError, "Giá phải là số nguyên từ 0 đến 999: x", lambda: parse_case("x 25 ; 3"))
    raises(ValueError, "Bảng giá phải xếp tăng dần", lambda: parse_case("12 40 25 ; 25"))
    raises(ValueError, "Bảng giá có tối đa 20 giá", lambda: parse_case(" ".join(["5"] * 21) + " ; 5"))
    assert parse_case(" ".join(["5"] * 20) + " ; 5")[0] == [5] * 20


def check_groups():
    assert groups_of([], 20) == ["rỗng"], "bảng giá rỗng chỉ thuộc nhóm rỗng"
    assert groups_of([15], 15) == ["một phần tử"], "một phần tử có mặt: không tính ở đầu, ở cuối"
    assert groups_of([15], 9) == ["một phần tử", "không có"]
    assert groups_of([12, 25, 25, 40], 25) == ["trùng nhau"] and groups_of([12, 25, 40], 25) == []
    assert groups_of([15, 15, 30], 15) == ["trùng nhau", "ở đầu"] and groups_of([10, 20], 20) == ["ở cuối"]
    assert groups_of([7, 7], 7) == ["trùng nhau", "ở đầu", "ở cuối"] and groups_of([12, 25, 40], 30) == ["không có"]
    assert groups_of([12, 25, 40], 5) == ["không có"] and groups_of([12, 25, 40], 12) == ["ở đầu"]
    values = [12, 25, 25]
    groups_of(values, 25)
    assert values == [12, 25, 25]


def check_missing_remove():
    cases = make_cases()
    copy = list(cases)
    assert missing_groups(cases) == ["rỗng", "một phần tử", "ở đầu", "ở cuối"] and cases == copy
    assert missing_groups([]) == GROUPS and missing_groups([([7, 7], 7)]) == ["rỗng", "một phần tử", "không có"]
    cases += [([], 20), ([15], 15), ([15, 15, 30], 15), ([10, 20], 20)]
    assert missing_groups(cases) == []
    assert remove_case(cases, " 4 ") == ([], 20) and missing_groups(cases) == ["rỗng"] and len(cases) == 6
    raises(ValueError, "Số thứ tự phải từ 1 đến 6", lambda: remove_case(cases, "0"))
    raises(ValueError, "Số thứ tự phải từ 1 đến 6", lambda: remove_case(cases, "7"))
    raises(ValueError, "Số thứ tự phải từ 1 đến 6", lambda: remove_case(cases, "hai"))
    assert len(cases) == 6
    big = [([k % 50, 60, 60 + k % 30], 60) for k in range(30000)]
    assert run_limited(lambda: missing_groups(big), 2, "30.000 dòng test phải xong trong 2 giây") == ["rỗng", "một phần tử", "ở đầu", "không có"]


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        '3. Xem nhóm biên còn thiếu',
        '3. [12, 25, 40] tìm 30 | không có',
        'Có 3 dòng test',
        '3. Xem nhóm biên còn thiếu',
        'Còn thiếu 4/6 nhóm biên: rỗng, một phần tử, ở đầu, ở cuối',
        '3. Xem nhóm biên còn thiếu',
        'Đã thêm dòng 4: [] tìm 20 | rỗng',
        '3. Xem nhóm biên còn thiếu',
        'Đã thêm dòng 5: [15] tìm 15 | một phần tử',
        '3. Xem nhóm biên còn thiếu',
        'Đã thêm dòng 6: [15, 15, 30] tìm 15 | trùng nhau, ở đầu',
        '3. Xem nhóm biên còn thiếu',
        'Còn thiếu 1/6 nhóm biên: ở cuối',
        '3. Xem nhóm biên còn thiếu',
        'Đã thêm dòng 7: [10, 20] tìm 20 | ở cuối',
        '3. Xem nhóm biên còn thiếu',
        'Bảng test đã phủ đủ 6 nhóm biên',
        '3. Xem nhóm biên còn thiếu',
        'Đã xóa: [] tìm 20 | rỗng',
        '3. Xem nhóm biên còn thiếu',
        'Còn thiếu 1/6 nhóm biên: rỗng',
        '3. Xem nhóm biên còn thiếu',
        'Lỗi: Bảng giá phải xếp tăng dần',
        '3. Xem nhóm biên còn thiếu',
        'Lỗi: Dòng test có dạng: các giá ; mức giá cần tìm',
        '3. Xem nhóm biên còn thiếu',
        'Lỗi: Số thứ tự phải từ 1 đến 6',
        '3. Xem nhóm biên còn thiếu',
        'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.',
        '3. Xem nhóm biên còn thiếu',
        'Bảng có 6 dòng test, còn thiếu 1 nhóm biên. Tạm biệt!',
    ])


CHECKS = [
    ("Đọc dòng test: bảng giá trống, giá sai, chưa xếp, quá 20 giá", check_parse),
    ("Xếp dòng test vào các nhóm biên", check_groups),
    ("Nhóm biên còn thiếu, xóa dòng test", check_missing_remove),
    ("Chạy thử main.py theo kịch bản phím", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '2',
    '; 20',
    '2',
    '15 ; 15',
    '2',
    '15 15 30 ; 15',
    '3',
    '2',
    '10 20 ; 20',
    '3',
    '4',
    '4',
    '3',
    '2',
    '12 40 25 ; 25',
    '2',
    '12 25 40',
    '4',
    '9',
    '0',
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
