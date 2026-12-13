// CSES 1143 — Hotel Queries (referencia)
// Árbol de segmentos de máximos; cada grupo baja desde la raíz al primer hotel con h >= r.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int sz;
vector<ll> t;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    sz = 1;
    while (sz < n) sz *= 2;
    t.assign(2 * sz, 0);
    for (int i = 0; i < n; i++) cin >> t[sz + i];
    for (int i = sz - 1; i >= 1; i--) t[i] = max(t[2 * i], t[2 * i + 1]);
    for (int j = 0; j < m; j++) {
        ll r;
        cin >> r;
        int res = 0;
        if (t[1] >= r) {
            int v = 1;
            while (v < sz) v = t[2 * v] >= r ? 2 * v : 2 * v + 1;
            res = v - sz + 1;
            t[v] -= r;
            for (v /= 2; v >= 1; v /= 2) t[v] = max(t[2 * v], t[2 * v + 1]);
        }
        cout << res << " \n"[j == m - 1];
    }
}
