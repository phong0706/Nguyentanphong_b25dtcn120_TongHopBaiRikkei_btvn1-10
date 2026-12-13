"""Kiểm tra tự động: chạy bằng lệnh  python kiem_tra.py"""

import os
import random
import subprocess
import sys

from dat_coc import PreorderList, chuan_hoa_ma, make_list, to_text

THU_MUC = os.path.dirname(os.path.abspath(__file__))


def muc_1_make_list_va_to_text():
    """make_list và to_text đúng chuỗi mẫu"""
    ds = make_list()
    assert to_text(ds.head) == "KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None", "to_text sai"
    assert ds.dem() == 5, "dem() phải bằng 5"
    assert ds.head.ma_khach == "KH101", "head phải là KH101"
    assert ds.tail.ma_khach == "KH105", "tail phải là KH105"
    assert to_text(PreorderList().head) == "None", "danh sách rỗng phải hiện None"


def muc_2_chen_dau_giua_cuoi():
    """Chèn ở vị trí 1, giữa, n+1 và khi danh sách rỗng: đổi head, tail đúng chỗ"""
    # Chèn đầu: đổi head
    ds = make_list()
    ds.chen_tai(1, "KH200")
    assert to_text(ds.head) == "KH200 -> KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None"
    assert ds.head.ma_khach == "KH200" and ds.tail.ma_khach == "KH105"

    # Chèn giữa: head, tail không đổi
    ds = make_list()
    ds.chen_tai(3, "KH201")
    assert to_text(ds.head) == "KH101 -> KH102 -> KH201 -> KH103 -> KH104 -> KH105 -> None"
    assert ds.tim_vi("KH201") == 3 and ds.get(4).ma_khach == "KH103"
    assert ds.tail.ma_khach == "KH105"

    # Chèn cuối (n+1): đổi tail
    ds = make_list()
    ds.chen_tai(6, "KH300")
    assert to_text(ds.head) == "KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> KH300 -> None"
    assert ds.tail.ma_khach == "KH300" and ds.tim_vi("KH300") == 6
    assert ds.them_cuoi("KH301") == 7 and ds.tail.ma_khach == "KH301"

    # Chèn vào danh sách rỗng: node mới vừa là head vừa là tail
    ds = PreorderList()
    ds.chen_tai(1, "KH1")
    assert ds.head is ds.tail and to_text(ds.head) == "KH1 -> None"


def muc_3_huy_dau_giua_cuoi_va_het():
    """Hủy ở vị trí 1, giữa, n và hủy đến hết: đổi head, tail đúng chỗ"""
    # Hủy đầu
    ds = make_list()
    assert ds.huy_tai(1) == "KH101"
    assert to_text(ds.head) == "KH102 -> KH103 -> KH104 -> KH105 -> None"
    assert ds.tail.ma_khach == "KH105"

    # Hủy giữa
    ds = make_list()
    assert ds.huy_tai(3) == "KH103"
    assert to_text(ds.head) == "KH101 -> KH102 -> KH104 -> KH105 -> None"
    assert ds.tail.ma_khach == "KH105"

    # Hủy cuối (vị trí n): tail phải lùi về KH104, sau đó đặt cọc vẫn nối đúng
    ds = make_list()
    assert ds.huy_tai(5) == "KH105"
    assert ds.tail.ma_khach == "KH104", "tail phải lùi về KH104"
    assert ds.them_cuoi("KH106") == 5, "khách mới phải ở vị trí 5"
    assert ds.tail.ma_khach == "KH106"
    assert to_text(ds.head) == "KH101 -> KH102 -> KH103 -> KH104 -> KH106 -> None"

    # Hủy đến hết: head và tail về None, rồi thêm lại vẫn đúng
    ds = PreorderList()
    ds.them_cuoi("KH1")
    assert ds.huy_tai(1) == "KH1"
    assert ds.head is None and ds.tail is None and ds.dem() == 0
    assert ds.them_cuoi("KH2") == 1
    assert ds.head is ds.tail and ds.head.ma_khach == "KH2"


def muc_4_bien_va_nhap_sai():
    """Vị trí biên, trang cuối, lỗi ValueError và chuẩn hóa mã"""
    ds = make_list()
    assert ds.get(0) is None and ds.get(6) is None, "vị trí ngoài danh sách phải trả về None"
    assert ds.get(5).ma_khach == "KH105"

    # Trang 3 khách
    assert list(ds.page(1)) == [(1, "KH101"), (2, "KH102"), (3, "KH103")]
    assert list(ds.page(4)) == [(4, "KH104"), (5, "KH105")], "trang cuối chỉ có 2 khách"
    assert list(ds.page(5)) == [(5, "KH105")], "trang cuối chỉ có 1 khách"
    assert list(ds.page(0)) == [] and list(ds.page(6)) == [], "vị trí ngoài thì không có trang"

    # Lỗi vị trí
    for ham, vi in [(lambda: ds.chen_tai(0, "KH9"), 0), (lambda: ds.chen_tai(7, "KH9"), 7),
                    (lambda: ds.huy_tai(0), 0), (lambda: ds.huy_tai(6), 6)]:
        try:
            ham()
        except ValueError:
            pass
        else:
            raise AssertionError(f"vị trí {vi} phải báo ValueError")
    try:
        PreorderList().huy_tai(1)
    except ValueError:
        pass
    else:
        raise AssertionError("hủy trong danh sách rỗng phải báo ValueError")

    assert ds.tim_vi("KH999") == 0, "mã không có thì trả về 0"
    assert ds.dem() == 5, "lỗi không được làm đổi số khách"

    # Chuẩn hóa mã
    assert chuan_hoa_ma("kh106") == "KH106", "chữ thường phải được chấp nhận"
    assert chuan_hoa_ma("  kh7 ") == "KH7", "khoảng trắng hai đầu phải bị bỏ"
    for sai in ["abc", "KH", "", "KH00a", "K H101", "VP003"]:
        assert chuan_hoa_ma(sai) is None, f"{sai!r} phải bị coi là sai dạng"


def muc_5_ngau_nhien_doi_chieu():
    """Chèn và hủy ngẫu nhiên 400 bước, đối chiếu với mô hình tham chiếu sau mỗi bước"""
    rng = random.Random(20260614)
    ds = PreorderList()
    ref = []                       # mô hình tham chiếu, chỉ dùng trong kiểm tra
    so_ma = 100
    for buoc in range(400):
        n = len(ref)
        if n == 0 or rng.random() < 0.55:
            so_ma += 1
            ma = f"KH{so_ma}"
            vi = rng.choice([1, n + 1, rng.randint(1, n + 1)])
            ds.chen_tai(vi, ma)
            ref.insert(vi - 1, ma)
        else:
            vi = rng.choice([1, n, rng.randint(1, n)])
            ma = ds.huy_tai(vi)
            assert ma == ref.pop(vi - 1), f"bước {buoc}: hủy {vi} trả về sai mã"

        # Kiểm tra trạng thái sau mỗi bước
        assert ds.dem() == len(ref), f"bước {buoc}: số khách sai"
        assert to_text(ds.head) == " -> ".join(ref + ["None"]), f"bước {buoc}: chuỗi sai"
        if ref:
            assert ds.tail.ma_khach == ref[-1] and ds.tail.tiep is None, f"bước {buoc}: tail sai"
        else:
            assert ds.head is None and ds.tail is None, f"bước {buoc}: rỗng nhưng head/tail chưa về None"


def muc_6_chay_main():
    """Chạy main.py với dãy lựa chọn có dữ liệu sai, kiểm tra thông báo theo thứ tự"""
    lenh = [
        "1", "1",                       # xem toàn bộ
        "1", "2", "4",                  # trang từ vị trí 4
        "1", "x",                       # cách xem sai
        "1", "2", "9",                  # vị trí trang sai
        "2", "kh106",                   # đặt cọc, chữ thường
        "2", "KH106",                   # mã đã có
        "2", "xyz",                     # mã sai dạng
        "3", "KH200", "0",              # chèn, vị trí 0
        "3", "KH200", "abc",            # chèn, vị trí không phải số
        "3", "KH200", "7",              # chèn cuối
        "3", "KH101",                   # chèn, mã đã có (không hỏi vị trí)
        "3", "KH201", "1",              # chèn đầu
        "4", "0",                       # hủy, vị trí 0
        "4", "8",                       # hủy cuối
        "4", "3",                       # hủy giữa
        "4", "1",                       # hủy đầu
        "1", "1",                       # xem toàn bộ
        "4", "5",                       # hủy cuối, rồi đặt cọc tiếp
        "2", "kh107",
        "4", "1", "4", "1", "4", "1", "4", "1", "4", "1",  # hủy đến hết
        "4",                            # hủy khi danh sách trống
        "1", "1",                       # xem danh sách rỗng
        "2", "kh108",                   # đặt cọc sau khi rỗng
        "9",                            # menu sai
        "6",                            # thoát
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
        "KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None",
        "Tổng: 5 khách",
        "4. KH104",
        "5. KH105",
        "Lựa chọn không hợp lệ.",
        "Vị trí không hợp lệ, phải từ 1 đến 5.",
        "Đã nhận cọc của KH106, vị trí 6.",
        "Mã KH106 đã có trong danh sách.",
        "Mã khách không hợp lệ",
        "Vị trí không hợp lệ, phải từ 1 đến 7.",
        "Đã chèn ưu tiên KH200 vào vị trí 7.",
        "Mã KH101 đã có trong danh sách.",
        "Đã chèn ưu tiên KH201 vào vị trí 1.",
        "Vị trí không hợp lệ, phải từ 1 đến 8.",
        "Đã hủy suất KH200 ở vị trí 8.",
        "Đã hủy suất KH102 ở vị trí 3.",
        "Đã hủy suất KH201 ở vị trí 1.",
        "KH101 -> KH103 -> KH104 -> KH105 -> KH106 -> None",
        "Đã hủy suất KH106 ở vị trí 5.",
        "Đã nhận cọc của KH107, vị trí 5.",
        "Đã hủy suất KH101 ở vị trí 1.",
        "Đã hủy suất KH103 ở vị trí 1.",
        "Đã hủy suất KH104 ở vị trí 1.",
        "Đã hủy suất KH105 ở vị trí 1.",
        "Đã hủy suất KH107 ở vị trí 1.",
        "Danh sách trống, không có suất nào để hủy.",
        "None",
        "Tổng: 0 khách",
        "Đã nhận cọc của KH108, vị trí 1.",
        "Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.",
    ]
    vi = 0
    for mau in cac_mau:
        pos = out.find(mau, vi)
        assert pos != -1, f"thiếu hoặc sai thứ tự thông báo: {mau!r}"
        vi = pos + len(mau)


if __name__ == "__main__":
    cac_muc = [
        ("Mục 1", muc_1_make_list_va_to_text),
        ("Mục 2", muc_2_chen_dau_giua_cuoi),
        ("Mục 3", muc_3_huy_dau_giua_cuoi_va_het),
        ("Mục 4", muc_4_bien_va_nhap_sai),
        ("Mục 5", muc_5_ngau_nhien_doi_chieu),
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