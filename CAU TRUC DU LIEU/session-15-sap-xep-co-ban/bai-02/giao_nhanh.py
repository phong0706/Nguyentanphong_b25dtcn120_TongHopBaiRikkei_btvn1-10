def bubble_sort(minutes):
    # Xếp tại chỗ list thời gian giao (phút) tăng dần bằng Bubble sort có cờ dừng sớm.
    # Trả về số lượt đã chạy, để màn hình giám sát biết hàm có dừng sớm hay không.
    n = len(minutes)
    passes = 0
    swapped = False
    for i in range(n - 1):
        passes += 1
        for j in range(n - 2 - i):
            if minutes[j] > minutes[j + 1]:
                minutes[j], minutes[j + 1] = minutes[j + 1], minutes[j]
                swapped = True
        if not swapped:
            break
    return passes


if __name__ == "__main__":
    today = [35, 20, 50, 15, 40, 25]
    passes = bubble_sort(today)
    print("Đơn mới trong ngày:", today, "| số lượt:", passes)
    board = [10, 15, 25, 20, 30, 45, 60]
    passes = bubble_sort(board)
    print("Bảng hôm qua + 1 đơn chen:", board, "| số lượt:", passes)
    done = [5, 10, 15]
    print("Bảng đã xếp: số lượt", bubble_sort(done))
