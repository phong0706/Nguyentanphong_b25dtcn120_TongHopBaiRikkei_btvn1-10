"""ZaloPay Wallet History - các hàm nghiệp vụ (không input()/print())."""
import timeit

RECURSION_SAFE = 500  # lịch sử không quá số này thì dùng đệ quy


def make_txs():
    """(Có sẵn - thay bằng bản của đề nếu khác) 6 giao dịch, số dư 411.000đ."""
    return [["ZP001", "NAP", 500000], ["ZP002", "CHI", 50000],
            ["ZP003", "CHI", 120000], ["ZP004", "NAP", 100000],
            ["ZP005", "CHI", 30000], ["ZP006", "NAP", 11000]]


def make_big_txs(n):
    """(Có sẵn - thay bằng bản của đề nếu khác) lịch sử giả lập n giao dịch."""
    txs = []
    for k in range(n):
        loai = "NAP" if k % 3 == 0 else "CHI"
        txs.append(["ZP%03d" % (k + 1), loai, 1000 + (k % 7) * 500])
    return txs


def format_money(amount):
    """Định dạng tiền: 411000 -> '411.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def signed(tx):
    """Số tiền có dấu của một giao dịch: NAP dương, CHI âm."""
    return tx[2] if tx[1] == "NAP" else -tx[2]


def net_rec(txs, i=0):
    """Số dư bằng đệ quy theo chỉ số (không cắt list)."""
    if i >= len(txs):                      # trường hợp cơ sở
        return 0
    return signed(txs[i]) + net_rec(txs, i + 1)


def net_loop(txs):
    """Số dư bằng vòng lặp."""
    total = 0
    for tx in txs:
        total += signed(tx)
    return total


def balance(txs):
    """Trả (số dư, tên cách tính). Tự chọn đệ quy/vòng lặp theo độ dài."""
    if len(txs) <= RECURSION_SAFE:
        return net_rec(txs), "đệ quy"
    return net_loop(txs), "vòng lặp"


def largest_spend(txs, i=0):
    """Khoản chi lớn nhất (đệ quy theo chỉ số); None nếu không có CHI.
    Bằng nhau thì lấy khoản đứng trước."""
    if i >= len(txs):
        return None
    rest = largest_spend(txs, i + 1)
    if txs[i][1] == "CHI" and (rest is None or txs[i][2] >= rest[2]):
        return txs[i]
    return rest


def next_code(txs):
    """Mã tiếp theo, ví dụ ZP007."""
    return "ZP%03d" % (len(txs) + 1)


def add_tx(txs, loai, amount):
    """Thêm giao dịch, trả mã mới.
    Ném ValueError('Loại phải là NAP hoặc CHI') / ('Số tiền phải là số nguyên dương')
    / ('Số dư không đủ: còn <tiền>'). Chi đúng bằng số dư thì được.
    (Đối chiếu lại thông báo với docstring gốc của đề.)"""
    loai = str(loai).strip().upper()
    if loai not in ("NAP", "CHI"):
        raise ValueError("Loại phải là NAP hoặc CHI")
    # Nhận cả số nguyên lẫn chuỗi số ("150000"); mọi thứ khác là dữ liệu sai
    try:
        if isinstance(amount, bool):
            raise ValueError
        if isinstance(amount, float):
            if not amount.is_integer():
                raise ValueError
            amount = int(amount)
        else:
            amount = int(str(amount).strip())
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    current = net_loop(txs)
    if loai == "CHI" and amount > current:
        raise ValueError("Số dư không đủ: còn " + format_money(current))
    code = next_code(txs)
    txs.append([code, loai, amount])
    return code


def benchmark(sizes=(200, 400, 800), number=200):
    """Trả list (n, ms đệ quy, ms vòng lặp) đo bằng timeit (ms / lần gọi)."""
    rows = []
    for n in sizes:
        data = make_big_txs(n)
        t_rec = timeit.timeit(lambda: net_rec(data), number=number) / number * 1000
        t_loop = timeit.timeit(lambda: net_loop(data), number=number) / number * 1000
        rows.append((n, t_rec, t_loop))
    return rows


def recursion_fails(n=5000):
    """True nếu net_rec gặp RecursionError với n giao dịch."""
    try:
        net_rec(make_big_txs(n))
        return False
    except RecursionError:
        return True
