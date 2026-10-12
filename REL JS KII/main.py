import sys

F = [0] * 93
F[1] = 1
F[2] = 1
for i in range(3, 93):
    F[i] = F[i - 2] + F[i - 1]

def find_char(n, i):
    if n == 1:
        return 'A'
    if n == 2:
        return 'B'
    
    if i <= F[n - 2]:
        return find_char(n - 2, i)
    else:
        return find_char(n - 1, i - F[n - 2])

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    results = []
    
    for _ in range(T):
        N = int(input_data[idx])
        K = int(input_data[idx + 1])
        idx += 2
        results.append(find_char(N, K))
        
    print("\n".join(results))

if __name__ == '__main__':
    solve()