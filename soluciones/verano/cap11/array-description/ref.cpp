// CSES 1746 — Array Description (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll MOD = 1'000'000'007;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> x(n);
    for (auto& v : x) cin >> v;
    vector<ll> dp(m + 2, 0), nd(m + 2);
    for (int v = 1; v <= m; v++) dp[v] = (x[0] == 0 || x[0] == v);
    for (int i = 1; i < n; i++) {
        for (int v = 1; v <= m; v++) {
            nd[v] = (x[i] == 0 || x[i] == v) ? (dp[v - 1] + dp[v] + dp[v + 1]) % MOD : 0;
        }
        swap(dp, nd);
    }
    ll ans = 0;
    for (int v = 1; v <= m; v++) ans = (ans + dp[v]) % MOD;
    cout << ans << '\n';
}
