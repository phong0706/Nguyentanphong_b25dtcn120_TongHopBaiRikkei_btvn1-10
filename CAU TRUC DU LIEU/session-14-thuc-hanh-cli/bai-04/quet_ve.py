"""Quét vé vào phòng chiếu Lotte Cinema: chặn vé quét hai lần, vé lạ, thống kê khách đã vào."""


def make_show():
    """Có sẵn. Vé của suất chiếu mẫu: mã vé -> ghế, theo thứ tự bán."""
    return {"LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
            "LT1005": "H10", "LT1006": "H11", "LT1007": "A01", "LT1008": "A02"}


def scan(tickets, scanned, code_text):
    """Quét một vé; trả ghế. scanned là set mã vé đã quét."""
    raise NotImplementedError


def refund(tickets, scanned, code_text):
    """Hoàn vé chưa quét; trả ghế được trả lại."""
    raise NotImplementedError


def arrived_line(tickets, scanned):
    """Dòng "Đã vào k/n khách"."""
    raise NotImplementedError


def not_arrived(tickets, scanned):
    """List "mã (ghế)" của vé chưa quét, theo thứ tự bán."""
    raise NotImplementedError
