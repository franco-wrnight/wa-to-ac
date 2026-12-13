// CSES 1637 — Removing Digits (referencia)
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> dp(n + 1, INT_MAX);
    dp[0] = 0;
    for (int x = 1; x <= n; x++)
        for (int y = x; y > 0; y /= 10) {
            int d = y % 10;
            if (d > 0) dp[x] = min(dp[x], dp[x - d] + 1);
        }
    cout << dp[n] << '\n';
}
