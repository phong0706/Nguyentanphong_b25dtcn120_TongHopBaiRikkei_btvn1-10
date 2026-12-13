"""Tự kiểm tra bài làm. Chạy trong thư mục của bài: python kiem_tra.py

Các mục đầu kiểm tra hàm nghiệp vụ; mục cuối chạy main.py, tự gõ lần lượt các phím trong KEYS
(cuối tệp) và kiểm tra các dòng thông báo bắt buộc xuất hiện đúng thứ tự. Không sửa tệp này.
"""
import os as _os
import subprocess as _sp
import sys as _sys
import threading as _threading
"""Kiểm tra tự động: chạy bằng lệnh  python kiem_tra.py"""

import os
import subprocess
import sys

from hang_cho import WaitingLine, chuan_hoa_ma, make_line, to_text

THU_MUC = os.path.dirname(os.path.abspath(__file__))


def muc_1_make_line_va_to_text():
    """make_line và to_text đúng chuỗi mẫu"""
    line = make_line()
    assert to_text(line.head) == "VP001 -> VP002 -> VP003 -> VP004 -> None", "to_text sai"
    assert line.dem() == 4, "dem() phải bằng 4"
    assert line.tail.ma_so == "VP004", "tail phải là VP004"
    assert to_text(WaitingLine().head) == "None", "hàng rỗng phải hiện None"


def muc_2_lay_so_khong_dung_lai():
    """Lấy số: số mới nối cuối, không dùng lại số đã cấp"""
    line = make_line()
    assert line.lay_so() == "VP005", "số mới phải là VP005"
    assert line.remove("VP005") is True, "bỏ VP005 phải thành công"
    assert line.lay_so() == "VP006", "không được dùng lại VP005"
    assert line.tail.ma_so == "VP006", "tail phải là VP006"


def muc_3_goi_het_va_hang_rong():
    """Gọi hết khách: IndexError khi rỗng, head và tail về None, lấy số sau đó vẫn đúng"""
    line = make_line()
    for ma in ["VP001", "VP002", "VP003", "VP004"]:
        assert line.remove_first() == ma, f"gọi phải ra {ma}"
    assert line.head is None and line.tail is None, "head và tail phải về None"
    try:
        line.remove_first()
    except IndexError as loi:
        assert str(loi) == "danh sách rỗng, không có phần tử để lấy", f"thông báo sai: {loi}"
    else:
        raise AssertionError("remove_first phải báo IndexError khi rỗng")
    assert line.lay_so() == "VP005", "sau khi rỗng, số mới vẫn là VP005"
    assert line.head is line.tail, "khách duy nhất vừa là head vừa là tail"
    assert to_text(line.head) == "VP005 -> None"


def muc_4_khach_cuoi_bo_ve():
    """Bẫy 1: khách cuối bỏ về, tail lùi, khách lấy số sau không bị mất"""
    line = make_line()
    assert line.remove("VP004") is True, "bỏ VP004 phải thành công"
    assert line.tail.ma_so == "VP003", "tail phải lùi về VP003"
    assert line.lay_so() == "VP005", "số mới phải là VP005"
    assert to_text(line.head) == "VP001 -> VP002 -> VP003 -> VP005 -> None", "VP005 phải nằm trong hàng"
    assert line.vi_tri("VP005") == 4, "VP005 phải ở vị trí 4"


def muc_5_bang_bien():
    """Bảng biên: remove_first, remove, vi_tri, chuan_hoa_ma"""
    # remove_first, một node
    mot = WaitingLine()
    mot.lay_so()
    assert mot.remove_first() == "VP001"
    assert mot.head is None and mot.tail is None

    # remove: hàng rỗng
    assert WaitingLine().remove("VP001") is False, "hàng rỗng: không bỏ được"

    # remove: một node, trúng cả head lẫn tail
    mot = WaitingLine()
    mot.lay_so()
    assert mot.remove("VP001") is True
    assert mot.head is None and mot.tail is None

    # remove: trúng head (nhiều node)
    a = make_line()
    assert a.remove("VP001") is True
    assert to_text(a.head) == "VP002 -> VP003 -> VP004 -> None"
    assert a.tail.ma_so == "VP004"

    # remove: trúng tail
    b = make_line()
    assert b.remove("VP004") is True
    assert to_text(b.head) == "VP001 -> VP002 -> VP003 -> None"
    assert b.tail.ma_so == "VP003"

    # remove: ở giữa
    c = make_line()
    assert c.remove("VP002") is True
    assert to_text(c.head) == "VP001 -> VP003 -> VP004 -> None"
    assert c.tail.ma_so == "VP004"

    # remove: không có trong hàng
    d = make_line()
    assert d.remove("VP999") is False, "mã không có phải trả về False"
    assert d.dem() == 4, "số khách không được đổi"

    # vi_tri
    assert make_line().vi_tri("VP003") == 3, "VP003 phải ở vị trí 3"
    assert make_line().vi_tri("VP999") == 0, "không có thì trả về 0"

    # chuan_hoa_ma
    assert chuan_hoa_ma("vp003") == "VP003", "chữ thường phải được chấp nhận"
    assert chuan_hoa_ma("  vp3 ") == "VP3", "khoảng trắng hai đầu phải bị bỏ"
    for sai in ["abc", "VP", "", "VP00a", "V P001"]:
        assert chuan_hoa_ma(sai) is None, f"{sai!r} phải bị coi là sai dạng"


def muc_6_chay_main():
    """Chạy main.py với dãy lựa chọn có dữ liệu sai, kiểm tra thông báo theo thứ tự"""
    lenh = [
        "1",           # xem hàng
        "3",           # gọi VP001
        "2",           # lấy số VP005
        "4", "vp003",  # tra vị trí, chữ thường
        "4", "abc",    # sai dạng
        "9",           # menu sai
        "5", "VP999",  # bỏ khách không có
        "5", "vp005",  # bỏ khách giữa hàng
        "5", "VP004",  # bỏ khách cuối
        "2",           # lấy số VP006 sau khi bỏ khách cuối
        "3", "3", "3", "3",  # gọi hết, lượt thứ tư là hàng rỗng
        "2",           # lấy số VP007 khi hàng rỗng
        "1",           # xem hàng
        "6",           # thoát
    ]
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    ket_qua = subprocess.run(
        [sys.executable, "main.py"],
        input="\n".join(lenh) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=THU_MUC,
        env=env,
        timeout=30,
    )
    assert ket_qua.returncode == 0, f"main.py kết thúc lỗi: {ket_qua.stderr}"
    assert "Traceback" not in ket_qua.stderr, "main.py có lỗi không được bắt"
    out = ket_qua.stdout

    cac_mau = [
        "VP001 -> VP002 -> VP003 -> VP004 -> None",
        "Đang chờ: 4 khách",
        "Mời khách số VP001 đến quầy.",
        "Đã cấp số VP005. Phía trước có 3 khách.",
        "VP003 đang ở vị trí 2, còn 1 khách phía trước.",
        "Số thứ tự không hợp lệ",
        "Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6.",
        "VP999 không có trong hàng chờ.",
        "Đã xóa VP005 khỏi hàng chờ.",
        "Đã xóa VP004 khỏi hàng chờ.",
        "Đã cấp số VP006. Phía trước có 2 khách.",
        "Mời khách số VP002 đến quầy.",
        "Mời khách số VP003 đến quầy.",
        "Mời khách số VP006 đến quầy.",
        "Không còn khách trong hàng chờ.",
        "Đã cấp số VP007. Phía trước có 0 khách.",
        "VP007 -> None",
        "Đang chờ: 1 khách",
    ]
    vi = 0
    for mau in cac_mau:
        pos = out.find(mau, vi)
        assert pos != -1, f"thiếu hoặc sai thứ tự thông báo: {mau!r}"
        vi = pos + len(mau)


if __name__ == "__main__":
    cac_muc = [
        ("Mục 1", muc_1_make_line_va_to_text),
        ("Mục 2", muc_2_lay_so_khong_dung_lai),
        ("Mục 3", muc_3_goi_het_va_hang_rong),
        ("Mục 4", muc_4_khach_cuoi_bo_ve),
        ("Mục 5", muc_5_bang_bien),
        ("Mục 6", muc_6_chay_main),
    ]
    so_dat = 0
    for ten, ham in cac_muc:
        try:
            ham()
            so_dat += 1
            print(f"{ten} [{ham.__doc__}]: ĐẠT")
        except AssertionError as loi:
            print(f"{ten} [{ham.__doc__}]: KHÔNG ĐẠT - {loi}")
        except Exception as loi:
            print(f"{ten} [{ham.__doc__}]: LỖI - {loi}")
    print(f"Kết quả: {so_dat}/{len(cac_muc)} mục đạt")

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
import hang_cho
from hang_cho import Node, WaitingLine, take_ticket, make_line, call_next, position, leave


def raises(kind, message, task):
    try:
        task()
    except kind as error:
        assert str(error) == message, f'báo "{error}", cần "{message}"'
        return
    raise AssertionError(f'phải báo {kind.__name__}("{message}")')


def build(*values):
    line = WaitingLine()
    for v in values:
        line.add_last(v)
    return line


def check_add_count_find():
    line = WaitingLine()
    assert line.count() == 0 and line.find("A") is None and line.to_text() == "None", "danh sách rỗng"
    line.add_last("A")
    assert line.head is line.tail and line.head.value == "A" and line.count() == 1, "một phần tử: head và tail cùng một node"
    line.add_last("B"); line.add_last("C")
    assert line.to_text() == "A -> B -> C -> None" and line.tail.value == "C" and line.tail.next is None
    assert line.count() == 3 and line.find("A") == 0 and line.find("C") == 2 and line.find("X") is None
    line.add_last("A")
    assert line.find("A") == 0, "find trả vị trí đầu tiên"


def check_remove_first():
    line = build("A", "B")
    assert line.remove_first() == "A" and line.to_text() == "B -> None"
    assert line.remove_first() == "B" and line.head is None and line.tail is None, "lấy node cuối cùng phải đưa cả head, tail về None"
    raises(IndexError, "danh sách rỗng, không có phần tử để lấy", line.remove_first)
    line.add_last("C")
    assert line.to_text() == "C -> None" and line.head is line.tail, "thêm lại sau khi rỗng"


def check_remove():
    line = build("A", "B", "C", "D")
    assert line.remove("X") is False and WaitingLine().remove("A") is False
    assert line.remove("A") is True and line.to_text() == "B -> C -> D -> None", "xóa head"
    assert line.remove("C") is True and line.to_text() == "B -> D -> None", "xóa giữa"
    assert line.remove("D") is True and line.tail.value == "B", "xóa tail thì tail lùi về node trước"
    line.add_last("E")
    assert line.to_text() == "B -> E -> None", f"thêm sau khi xóa tail ra {line.to_text()}"
    assert line.remove("B") and line.remove("E") and line.head is None and line.tail is None, "xóa node duy nhất"


def check_business():
    line = make_line()
    assert line.to_text() == "VP001 -> VP002 -> VP003 -> VP004 -> None" and line.issued == 4
    assert call_next(line) == "VP001" and take_ticket(line) == "VP005"
    assert position(line, " vp003 ") == 2 and position(line, "VP005") == 4
    for bad in ["VP3", "VX003", "VP00a", "", "VP0001"]:
        raises(ValueError, "Số thứ tự phải có dạng VP và 3 chữ số", lambda: position(line, bad))
    raises(ValueError, "Không có số VP001 trong hàng chờ", lambda: position(line, "VP001"))
    assert leave(line, "vp005") == "VP005" and take_ticket(line) == "VP006"
    assert line.to_text() == "VP002 -> VP003 -> VP004 -> VP006 -> None"
    raises(ValueError, "Không có số VP009 trong hàng chờ", lambda: leave(line, "VP009"))


def check_no_list():
    for name in ("add_last", "remove_first", "count", "find", "remove"):
        body = inspect.getsource(getattr(WaitingLine, name)).split('"""', 2)[-1]
        assert "[" not in body and "list(" not in body and ".append(" not in body, f"{name} không được dùng list Python"


def check_cli():
    out = run_cli()
    appear_in_order(out, [
        "VP001 -> VP002 -> VP003 -> VP004 -> None", "Đang chờ: 4 khách", "Mời khách số VP001 đến quầy.",
        "Đã cấp số VP005. Phía trước có 3 khách.", "VP003 đang ở vị trí 2, còn 1 khách phía trước.",
        "Lỗi: Số thứ tự phải có dạng VP và 3 chữ số", "Khách số VP005 đã rời hàng chờ.", "Đã cấp số VP006. Phía trước có 3 khách.",
        "VP002 -> VP003 -> VP004 -> VP006 -> None", "Lỗi: Không có số VP001 trong hàng chờ", "Mời khách số VP006 đến quầy.",
        "Không còn khách trong hàng chờ.", "Đã cấp số VP007. Phía trước có 0 khách.", "VP007 -> None",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.", "Bưu cục đóng cửa. Hẹn gặp lại!",
    ])


CHECKS = [
    ("add_last, count, find trên danh sách rỗng, một node, nhiều node", check_add_count_find),
    ("remove_first, lấy hết rồi thêm lại", check_remove_first),
    ("remove trúng head, giữa, tail, node duy nhất", check_remove),
    ("cấp số, tra vị trí, khách bỏ về, dữ liệu sai", check_business),
    ("không dùng list Python trong các phương thức", check_no_list),
    ("chạy thử main.py với các thao tác mẫu", check_cli),
]


# Các phím mục cuối tự gõ vào main.py, theo thứ tự (chuỗi rỗng là bấm Enter không nhập gì).
KEYS = [
    '1',
    '3',
    '2',
    '4',
    'vp003',
    '4',
    'VP3',
    '5',
    'VP005',
    '2',
    '1',
    '5',
    'VP001',
    '3',
    '3',
    '3',
    '3',
    '3',
    '2',
    '1',
    'x',
    '6',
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
