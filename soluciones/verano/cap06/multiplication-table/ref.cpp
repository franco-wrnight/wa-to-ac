// Codeforces 448D — Multiplication Table (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ll n, m, k;
    cin >> n >> m >> k;
    // cuantos(x) = cantidad de celdas i·j <= x; buscamos el menor x con cuantos(x) >= k
    auto cuantos = [&](ll x) {
        ll c = 0;
        for (ll i = 1; i <= min(n, x); i++) c += min(m, x / i);
        return c;
    };
    ll lo = 0, hi = n * m;  // cuantos(lo) < k <= cuantos(hi)
    while (hi - lo > 1) {
        ll mid = lo + (hi - lo) / 2;
        if (cuantos(mid) >= k) hi = mid;
        else lo = mid;
    }
    cout << hi << '\n';
}
