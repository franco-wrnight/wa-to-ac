// CSES 1093 — Two Sets II (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll MOD = 1e9 + 7;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    ll s = (ll)n * (n + 1) / 2;
    if (s % 2) {
        cout << 0 << '\n';
        return 0;
    }
    int t = s / 2;
    // el n va siempre en el segundo conjunto: así cada partición se cuenta una sola vez
    vector<ll> dp(t + 1, 0);
    dp[0] = 1;
    for (int i = 1; i < n; i++)
        for (int j = t; j >= i; j--) dp[j] = (dp[j] + dp[j - i]) % MOD;
    cout << dp[t] << '\n';
}
