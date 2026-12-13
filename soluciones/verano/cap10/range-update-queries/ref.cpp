// CSES 1651 — Range Update Queries (referencia)
// Fenwick sobre el arreglo de diferencias: sumar u en [a, b] es +u en a y -u en b + 1.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n;
vector<ll> bit;
void add(int i, ll v) {
    for (; i <= n; i += i & -i) bit[i] += v;
}
ll pref(int i) {
    ll s = 0;
    for (; i > 0; i -= i & -i) s += bit[i];
    return s;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    bit.assign(n + 2, 0);
    vector<ll> x(n + 1);
    for (int i = 1; i <= n; i++) cin >> x[i];
    while (q--) {
        int t;
        cin >> t;
        if (t == 1) {
            int a, b;
            ll u;
            cin >> a >> b >> u;
            add(a, u);
            if (b + 1 <= n) add(b + 1, -u);
        } else {
            int k;
            cin >> k;
            cout << x[k] + pref(k) << '\n';
        }
    }
}
