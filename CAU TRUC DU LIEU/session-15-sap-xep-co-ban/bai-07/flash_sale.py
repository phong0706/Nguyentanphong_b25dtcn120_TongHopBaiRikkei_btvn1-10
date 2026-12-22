def insert_sorted(board, price):
    # Chèn price vào list board đã xếp tăng dần (một lượt của Insertion sort).
    # Quy tắc: món mới đứng SAU các món cùng giá đã có. Trả về vị trí đã chèn để giao diện tô sáng.
    board.append(price)
    j = len(board) - 2
    while j >= 0 and board[j] > price:
        board[j + 1] = board[j]
        j -= 1
    board[j + 1] = price
    return j + 1


if __name__ == "__main__":
    board = [49, 79, 99, 99, 149]
    for price in (89, 99, 29, 199):
        pos = insert_sorted(board, price)
        print("Thêm %3d -> vị trí %d:" % (price, pos), board)
    empty = []
    print("Bảng trống, thêm 59 -> vị trí", insert_sorted(empty, 59), empty)