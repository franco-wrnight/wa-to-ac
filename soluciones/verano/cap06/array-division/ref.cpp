// CSES 1085 — Array Division (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<ll> x(n);
    ll mx = 0, tot = 0;
    for (auto& v : x) cin >> v, mx = max(mx, v), tot += v;
    // P(S): se puede dividir en <= k partes con suma <= S (monótono en S)
    auto partes = [&](ll S) {
        int cnt = 1;
        ll cur = 0;
        for (ll v : x) {
            if (cur + v > S) cnt++, cur = 0;
            cur += v;
        }
        return cnt;
    };
    ll lo = mx - 1, hi = tot;  // P(lo) falso, P(hi) verdadero
    while (hi - lo > 1) {
        ll m = lo + (hi - lo) / 2;
        if (partes(m) <= k) hi = m;
        else lo = m;
    }
    cout << hi << '\n';
}
