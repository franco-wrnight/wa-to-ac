// CSES 1620 — Factory Machines (referencia: binaria sobre la respuesta)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll t;
    cin >> n >> t;
    vector<ll> k(n);
    for (auto& v : k) cin >> v;
    auto alcanza = [&](ll T) {  // ¿en T segundos se hacen t productos? (corta antes de desbordar)
        ll hechos = 0;
        for (ll v : k) {
            hechos += T / v;
            if (hechos >= t) return true;
        }
        return false;
    };
    ll lo = 0, hi = *min_element(k.begin(), k.end()) * t;  // alcanza(lo) falso, alcanza(hi) verdadero
    while (hi - lo > 1) {
        ll mid = lo + (hi - lo) / 2;
        if (alcanza(mid)) hi = mid;
        else lo = mid;
    }
    cout << hi << '\n';
}
