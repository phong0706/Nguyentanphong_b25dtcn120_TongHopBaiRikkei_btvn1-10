"""Nghiên cứu độ chính xác và hiệu năng của cửa sổ trượt trên số thực (doanh thu)."""

import time
import math
import random
import sys


def simulate_float_window():
    """Sinh 200.000 giá trị số thực và so sánh 3 cách tính cửa sổ trượt."""
    print(f"Phiên bản Python: {sys.version}")
    
    # Sinh dữ liệu ngẫu nhiên có vài giá trị rất lớn
    random.seed(42)
    n = 200_000
    k = 24
    
    data_float = [random.uniform(10.0, 1000.0) for _ in range(n)]
    for i in range(0, n, 1000):
        data_float[i] = 1_000_000.0  # Chèn giá trị lớn
        
    # Cách 1: Trượt trực tiếp trên số thực
    start_time = time.perf_counter()
    curr = sum(data_float[:k])
    res_float = [curr]
    for i in range(k, n):
        curr = curr - data_float[i - k] + data_float[i]
        res_float.append(curr)
    t_float = time.perf_counter() - start_time
    
    # Cách 2: Tính lại từng cửa sổ bằng math.fsum (coi là chuẩn chính xác)
    start_time = time.perf_counter()
    res_exact = []
    for i in range(n - k + 1):
        res_exact.append(math.fsum(data_float[i:i + k]))
    t_exact = time.perf_counter() - start_time
    
    # Cách 3: Đổi sang đơn vị nguyên (nhân 100), trượt, rồi chia lại
    scale = 100
    data_int = [int(round(x * scale)) for x in data_float]
    start_time = time.perf_counter()
    curr_int = sum(data_int[:k])
    res_int = [curr_int / scale]
    for i in range(k, n):
        curr_int = curr_int - data_int[i - k] + data_int[i]
        res_int.append(curr_int / scale)
    t_int = time.perf_counter() - start_time
    
    # Tính độ lệch
    max_diff_float = max(abs(a - b) for a, b in zip(res_float, res_exact))
    last_diff_float = abs(res_float[-1] - res_exact[-1])
    
    max_diff_int = max(abs(a - b) for a, b in zip(res_int, res_exact))
    last_diff_int = abs(res_int[-1] - res_exact[-1])
    
    print(f"Thời gian - Trượt số thực: {t_float:.4f}s | fsum (chuẩn): {t_exact:.4f}s | Trượt số nguyên: {t_int:.4f}s")
    print(f"Độ lệch tối đa so với chuẩn (Trượt số thực): {max_diff_float:.10f}")
    print(f"Độ lệch ở cửa sổ cuối (Trượt số thực): {last_diff_float:.10f}")
    print(f"Độ lệch tối đa so với chuẩn (Đổi số nguyên): {max_diff_int:.10f}")


if __name__ == "__main__":
    simulate_float_window()