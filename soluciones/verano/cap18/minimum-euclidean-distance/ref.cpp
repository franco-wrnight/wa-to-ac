// CSES 2194 — Minimum Euclidean Distance (referencia: barrido por x con set por y)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<ll, ll>> p(n);
    for (auto& [x, y] : p) cin >> x >> y;
    sort(p.begin(), p.end());
    // d2 = mejor distancia al cuadrado; d = ceil(sqrt(d2)) como ventana entera
    ll d2 = LLONG_MAX;
    auto raiz = [](ll v) {  // menor r con r*r >= v
        ll r = sqrtl((long double)v);
        while (r > 0 && (__int128)(r - 1) * (r - 1) >= v) r--;
        while ((__int128)r * r < v) r++;
        return r;
    };
    set<pair<ll, ll>> activos;  // (y, x)
    int izq = 0;
    for (int i = 0; i < n; i++) {
        auto [x, y] = p[i];
        ll d = d2 == LLONG_MAX ? LLONG_MAX / 4 : raiz(d2);
        while (izq < i && x - p[izq].first > d) {
            activos.erase({p[izq].second, p[izq].first});
            izq++;
        }
        auto it = activos.lower_bound({y - d, LLONG_MIN});
        for (; it != activos.end() && it->first <= y + d; ++it) {
            ll dx = x - it->second, dy = y - it->first;
            d2 = min(d2, dx * dx + dy * dy);
        }
        activos.insert({y, x});
    }
    cout << d2 << '\n';
}
