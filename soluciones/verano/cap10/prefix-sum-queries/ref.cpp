// CSES 2166 — Prefix Sum Queries (referencia)
// Árbol de segmentos: cada nodo guarda (suma, mejor prefijo, contando el vacío = 0).
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Nodo {
    ll suma, pref;
};
Nodo unir(const Nodo& a, const Nodo& b) { return {a.suma + b.suma, max(a.pref, a.suma + b.pref)}; }

int sz;
vector<Nodo> t;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    sz = 1;
    while (sz < n) sz *= 2;
    t.assign(2 * sz, {0, 0});
    for (int i = 0; i < n; i++) {
        ll x;
        cin >> x;
        t[sz + i] = {x, max(0LL, x)};
    }
    for (int i = sz - 1; i >= 1; i--) t[i] = unir(t[2 * i], t[2 * i + 1]);
    while (q--) {
        int tipo;
        cin >> tipo;
        if (tipo == 1) {
            int k;
            ll u;
            cin >> k >> u;
            int v = sz + k - 1;
            t[v] = {u, max(0LL, u)};
            for (v /= 2; v >= 1; v /= 2) t[v] = unir(t[2 * v], t[2 * v + 1]);
        } else {
            int a, b;
            cin >> a >> b;
            Nodo L{0, 0}, R{0, 0};
            for (int l = a - 1 + sz, r = b + sz; l < r; l /= 2, r /= 2) {
                if (l & 1) L = unir(L, t[l++]);
                if (r & 1) R = unir(t[--r], R);
            }
            cout << unir(L, R).pref << '\n';
        }
    }
}
