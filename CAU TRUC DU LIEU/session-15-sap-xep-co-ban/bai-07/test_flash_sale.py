import random
from flash_sale import insert_sorted


def test_chen_giua():
    board = [49, 79, 99, 149]
    assert insert_sorted(board, 89) == 2
    assert board == [49, 79, 89, 99, 149]


def test_cung_gia_dung_sau():
    board = [49, 99, 99, 149]
    assert insert_sorted(board, 99) == 3


def test_chen_len_dau_va_cuoi():
    board = [49, 79]
    assert insert_sorted(board, 29) == 0 and board == [29, 49, 79]
    assert insert_sorted(board, 199) == 3 and board == [29, 49, 79, 199]


def test_bang_trong():
    board = []
    assert insert_sorted(board, 59) == 0 and board == [59]


def test_ngau_nhien():
    rng = random.Random(7)
    for _ in range(300):
        board = sorted(rng.randint(1, 30) for _ in range(rng.randint(0, 10)))
        price = rng.randint(0, 31)
        expected_pos = sum(1 for x in board if x <= price)
        pos = insert_sorted(board, price)
        assert board == sorted(board) and pos == expected_pos and board[pos] == price
