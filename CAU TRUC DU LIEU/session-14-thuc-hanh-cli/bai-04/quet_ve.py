def make_show():
    """Có sẵn: trả về suất chiếu dạng {mã vé: ghế}, theo thứ tự bán."""
    return {
        "LT1001": "F07",
        "LT1002": "F08",
        "LT1003": "G01",
        "LT1004": "G02",
        "LT1005": "H10",
        "LT1006": "H11",
        "LT1007": "A01",
        "LT1008": "A02",
    }


def scan(show, scanned, ma_ve):
    """Quét vé ở cửa. Trả về ghế nếu hợp lệ. Lỗi thì ném ValueError và không đổi scanned.
    Mã vé không phân biệt hoa thường, bỏ khoảng trắng hai đầu."""
    ma = ma_ve.strip().upper()                    # Bẫy: 'lt1001 ' -> 'LT1001'
    if ma not in show:                            # Vé lạ hoặc vé đã hoàn (đã bị xóa khỏi show)
        raise ValueError(f"Vé không thuộc suất chiếu này: {ma}")
    if ma in scanned:                             # Bẫy 1: quét hai lần
        raise ValueError(f"Vé {ma} đã quét, ghế {show[ma]}")
    scanned.add(ma)                               # Tra set và dict đều O(1), không duyệt danh sách
    return show[ma]


def refund(show, scanned, ma_ve):
    """Hoàn vé chưa quét. Trả về ghế được mở bán lại và xóa vé khỏi show.
    Lỗi thì ném ValueError và không đổi show hay scanned."""
    ma = ma_ve.strip().upper()
    if ma in scanned:                             # Bẫy 3: vé đã quét không được hoàn
        raise ValueError("Vé đã quét, không hoàn được")
    if ma not in show:                            # Bẫy 2: vé lạ hoặc vé đã hoàn rồi
        raise ValueError(f"Vé không thuộc suất chiếu này: {ma}")
    return show.pop(ma)                           # Xóa khỏi dict và trả về ghế, O(1)


def arrived_line(show, scanned):
    """Trả về dòng 'Đã vào k/n khách'. n là số vé còn trong suất (đã trừ vé hoàn)."""
    return f"Đã vào {len(scanned)}/{len(show)} khách"


def not_arrived(show, scanned):
    """Trả về danh sách 'mã (ghế)' của vé chưa vào, theo thứ tự bán. Không có thì trả về []."""
    return [f"{ma} ({ghe})" for ma, ghe in show.items() if ma not in scanned]