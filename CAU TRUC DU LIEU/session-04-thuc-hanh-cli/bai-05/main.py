"""ZaloPay Wallet History CLI."""
from vi_dien_tu import (make_txs, make_big_txs, balance, largest_spend,
                        add_tx, benchmark, recursion_fails, format_money,
                        RECURSION_SAFE)

MENU = """===== ZALOPAY - LỊCH SỬ VÍ =====
1. Xem số dư và khoản chi lớn nhất
2. Nạp hoặc chi
3. Nạp lịch sử dài (giả lập)
4. Đo đệ quy và vòng lặp
5. Thoát"""


def show_balance(txs):
    """Chức năng 1."""
    total, how = balance(txs)
    print(f"Số dư: {format_money(total)} (tính bằng {how}, {len(txs)} giao dịch)")
    if len(txs) <= RECURSION_SAFE:
        top = largest_spend(txs)
        if top is None:
            print("Khoản chi lớn nhất: chưa có khoản chi")
        else:
            print(f"Khoản chi lớn nhất: {top[0]} {format_money(top[2])}")


def do_add(txs):
    """Chức năng 2."""
    loai = input("Loại (NAP/CHI): ")
    raw = input("Số tiền (đồng): ")
    try:
        code = add_tx(txs, loai, raw)
        print(f"Đã ghi {code}. Số dư: {format_money(balance(txs)[0])}")
    except ValueError as err:
        print(f"Lỗi: {err}")


def do_benchmark():
    """Chức năng 4."""
    print("n | đệ quy (ms) | vòng lặp (ms)")
    for n, t_rec, t_loop in benchmark():
        print(f"{n} | {t_rec:.3f} | {t_loop:.3f}")
    kq = "gặp RecursionError" if recursion_fails(5000) else "không gặp RecursionError"
    print(f"Đệ quy với 5000 giao dịch: {kq}")


def main():
    txs = make_txs()
    while True:
        print(MENU)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break
        if choice == "1":
            show_balance(txs)
        elif choice == "2":
            do_add(txs)
        elif choice == "3":
            txs.extend(make_big_txs(20000))
            print(f"Đã nạp thêm 20000 giao dịch. Tổng: {len(txs)} giao dịch")
        elif choice == "4":
            do_benchmark()
        elif choice == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        print()


if __name__ == "__main__":
    main()
