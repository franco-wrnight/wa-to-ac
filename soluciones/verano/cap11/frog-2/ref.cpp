// AtCoder EDPC B — Frog 2 (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<ll> h(n), dp(n, LLONG_MAX);
    for (auto& x : h) cin >> x;
    dp[0] = 0;
    for (int i = 1; i < n; i++)
        for (int j = max(0, i - k); j < i; j++) dp[i] = min(dp[i], dp[j] + llabs(h[i] - h[j]));
    cout << dp[n - 1] << '\n';
}
