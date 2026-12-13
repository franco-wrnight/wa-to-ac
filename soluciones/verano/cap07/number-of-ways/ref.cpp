// Codeforces 466C — Number of Ways (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> p(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        ll a;
        cin >> a;
        p[i] = p[i - 1] + a;
    }
    ll tot = p[n];
    if (tot % 3 != 0) {
        cout << 0 << '\n';
        return 0;
    }
    ll s = tot / 3, ans = 0, primeros = 0;  // primeros = cortes i (1 <= i < j) con p[i] = s
    for (int j = 2; j < n; j++) {           // segundo corte: p[j] = 2s y quedan elementos después
        if (p[j - 1] == s) primeros++;
        if (p[j] == 2 * s) ans += primeros;
    }
    cout << ans << '\n';
}
