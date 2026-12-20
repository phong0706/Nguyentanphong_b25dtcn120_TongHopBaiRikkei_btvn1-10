"""Hàng chờ pha chế của The Coffee House: xếp theo giờ đặt, phục vụ đơn sớm nhất, đo hai cách xếp."""
import random
import sys
import timeit


def make_orders():
    """Có sẵn. Dữ liệu mẫu: list đơn (mã, giờ đặt HH:MM, món) theo thứ tự máy nhận đơn."""
    return [("CH101", "08:05", "Cà phê sữa đá"), ("CH102", "08:07", "Trà đào"), ("CH104", "08:06", "Bạc xỉu"),
            ("CH103", "08:07", "Latte"), ("CH105", "08:10", "Cold brew")]


def check_time(text):
    """Giờ HH:MM từ 07:00 đến 22:00; trả chuỗi đã bỏ khoảng trắng."""
    raise NotImplementedError


def add_order(orders, code, time_text, drink):
    """Nhận đơn mới vào cuối; mã CH + 3 chữ số, không trùng; trả mã."""
    raise NotImplementedError


def insertion_view(orders):
    """List MỚI theo giờ đặt tăng dần, cùng giờ theo mã; Insertion sort; không sửa orders."""
    raise NotImplementedError


def selection_view(orders):
    """Cùng kết quả với insertion_view nhưng bằng Selection sort (để đo so sánh)."""
    raise NotImplementedError


def serve(orders):
    """Lấy ra đơn sớm nhất (theo insertion_view) khỏi hàng chờ; trả đơn đó."""
    raise NotImplementedError


def bench(size):
    """(size, ms Insertion, ms Selection, số byte của list chép) trên hàng chờ gần xếp xong: đã xếp rồi chen 5 đơn muộn ở đầu."""
    raise NotImplementedError
