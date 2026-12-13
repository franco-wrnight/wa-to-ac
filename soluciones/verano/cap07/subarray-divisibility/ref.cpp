// CSES 1662 — Subarray Divisibility (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> cnt(n, 0);  // cnt[r] = prefijos con resto r (módulo n, normalizado)
    cnt[0] = 1;            // el prefijo vacío
    ll p = 0, ans = 0;
    for (int i = 0; i < n; i++) {
        ll a;
        cin >> a;
        p = ((p + a) % n + n) % n;
        ans += cnt[p]++;
    }
    cout << ans << '\n';
}
