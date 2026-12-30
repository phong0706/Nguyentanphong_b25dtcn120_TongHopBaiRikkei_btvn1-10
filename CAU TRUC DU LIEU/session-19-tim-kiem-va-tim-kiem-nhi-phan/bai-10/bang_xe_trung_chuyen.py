"""Bảng giờ xe trung chuyển từ kho tổng GHN: tra chuyến kế tiếp và chuyến trong khung giờ bằng bisect."""
from bisect import bisect_left, bisect_right


def valid_time(t):
    """Có sẵn. True nếu t đúng dạng "HH:MM" với giờ 00–23, phút 00–59."""
    return len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit() and int(t[:2]) < 24 and int(t[3:]) < 60


def next_departures(times, now, k):
    """List tối đa k giờ chạy đầu tiên từ now trở đi (gồm chuyến đúng now); times đã xếp tăng dần."""
    raise NotImplementedError


def board_line(times, now):
    """Dòng bảng điện tử: "Chuyến kế tiếp: HH:MM" hoặc "Hết chuyến hôm nay"; giờ sai trả thông báo."""
    raise NotImplementedError


def departures_between(times, start, end):
    """List giờ chạy trong khung [start, end], gồm cả hai đầu; khung sai hoặc giờ sai trả thông báo."""
    raise NotImplementedError


if __name__ == "__main__":
    times = ["05:30", "06:15", "07:00", "07:00", "08:45", "10:30", "13:00", "16:20", "21:00"]
    for now in ["06:50", "07:00", "21:00", "21:01", "7:00"]:
        print(now, "|", board_line(times, now))
    print(next_departures(times, "07:00", 3))
    print(next_departures(times, "20:00", 3))
    print(departures_between(times, "07:00", "13:00"))
    print(departures_between(times, "13:00", "07:00"))
    print(board_line([], "06:00"))
