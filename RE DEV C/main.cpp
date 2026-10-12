#include <iostream>
#include <vector>

using namespace std;

int N, K;
vector<int> A;
vector<vector<int>> res;

void Try(int i) {
    for (int j = A[i - 1] + 1; j <= N - K + i; ++j) {
        A[i] = j;
        if (i == K) {
            res.push_back(A);
        } else {
            Try(i + 1);
        }
    }
}

void solve() {
    cin >> N >> K;
    A.assign(K + 1, 0);
    res.clear();

    Try(1);

    for (int i = (int)res.size() - 1; i >= 0; --i) {
        for (int j = 1; j <= K; ++j) {
            cout << res[i][j] << (j == K ? "" : " ");
        }
        cout << "\n";
    }
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int T;
    cin >> T;
    while (T--) {
        solve();
    }
    
    return 0;
}