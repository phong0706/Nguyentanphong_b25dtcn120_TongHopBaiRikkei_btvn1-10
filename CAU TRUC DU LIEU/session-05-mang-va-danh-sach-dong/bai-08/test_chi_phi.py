import pytest
from chi_phi import queue_cost, shift_cost


def test_empty_list():
    with pytest.raises(ValueError, match="chỉ số không hợp lệ"):
        shift_cost("pop", 0, 0)
    assert shift_cost("insert", 0, 0) == 0
    assert queue_cost(0, 5) == 0


def test_negative_n_index():
    assert shift_cost("pop", 6, -6) == 5
    assert shift_cost("insert", 6, -6) == 6


def test_very_negative_insert_index():
    assert shift_cost("insert", 6, -99) == 6


def test_k_greater_than_n_queue_cost():
    assert queue_cost(5, 10) == 10