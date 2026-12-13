// CSES 1723 — Graph Paths I (referencia: matriz de adyacencia elevada a k)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using ull = unsigned long long;
const ull MOD = 1e9 + 7;
using Mat = vector<vector<ull>>;

int n;
Mat mult(const Mat& A, const Mat& B) {
    Mat C(n, vector<ull>(n, 0));
    for (int i = 0; i < n; i++)
        for (int t = 0; t < n; t++) {
            ull a = A[i][t];
            if (!a) continue;
            for (int j = 0; j < n; j++) C[i][j] = (C[i][j] + a * B[t][j]) % MOD;
        }
    return C;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int m;
    ll k;
    cin >> n >> m >> k;
    Mat A(n, vector<ull>(n, 0)), R(n, vector<ull>(n, 0));
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        A[a - 1][b - 1]++;
    }
    for (int i = 0; i < n; i++) R[i][i] = 1;
    for (; k; k >>= 1) {
        if (k & 1) R = mult(R, A);
        A = mult(A, A);
    }
    cout << R[0][n - 1] % MOD << '\n';
}
