// Codeforces 455A — Boredom (referencia)
// cnt[v] = cuántas veces aparece v; dp[v] = mejor puntaje usando valores <= v.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const int MAXV = 100000;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> cnt(MAXV + 1, 0), dp(MAXV + 1, 0);
    for (int i = 0; i < n; i++) {
        int a;
        cin >> a;
        cnt[a]++;
    }
    dp[1] = cnt[1];
    for (int v = 2; v <= MAXV; v++) dp[v] = max(dp[v - 1], dp[v - 2] + cnt[v] * v);
    cout << dp[MAXV] << '\n';
}
