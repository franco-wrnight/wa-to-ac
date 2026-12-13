// AtCoder EDPC O — Matching (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const int MOD = 1e9 + 7;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<int>> a(n, vector<int>(n));
    for (auto& f : a)
        for (auto& x : f) cin >> x;
    // dp[mask] = formas de emparejar los primeros popcount(mask) hombres con las mujeres de mask
    vector<int> dp(1 << n, 0);
    dp[0] = 1;
    for (int mask = 0; mask < (1 << n); mask++) {
        if (!dp[mask]) continue;
        int i = __builtin_popcount(mask);
        if (i == n) continue;
        for (int j = 0; j < n; j++)
            if (a[i][j] && !(mask >> j & 1)) {
                int& d = dp[mask | 1 << j];
                d = (d + dp[mask]) % MOD;
            }
    }
    cout << dp[(1 << n) - 1] << '\n';
}
