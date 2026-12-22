def selection_sort_dem(a):
    # Selection sort tại chỗ; trả về số phép so sánh hai phần tử.
    dem = 0
    n = len(a)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            dem += 1
            if a[j] < a[min_index]:
                min_index = j
        a[i], a[min_index] = a[min_index], a[i]
    return dem


def bubble_sort_dem(a):
    # Bubble sort có cờ, tại chỗ; trả về số phép so sánh hai phần tử.
    dem = 0
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            dem += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return dem


def insertion_sort_dem(a):
    # Insertion sort tại chỗ; trả về số phép so sánh hai phần tử.
    dem = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            dem += 1
            if not a[j] > key:
                break
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return dem


if __name__ == "__main__":
    cases = [("đã xếp", [12, 18, 25, 31, 40]), ("gần xếp xong", [12, 25, 18, 31, 40]),
             ("xáo trộn", [31, 12, 40, 18, 25]), ("xếp ngược", [40, 31, 25, 18, 12])]
    print("Dữ liệu        Selection Bubble Insertion")
    for name, data in cases:
        print("%-14s %9d %6d %9d" % (name, selection_sort_dem(data[:]), bubble_sort_dem(data[:]),
                                       insertion_sort_dem(data[:])))
