// Codeforces 339D — Xenia and Bit Operations (referencia)
// Árbol de segmentos donde los nodos a altura impar (contando las hojas como 0) hacen OR y
// los de altura par hacen XOR.
#include <bits/stdc++.h>
using namespace std;

int n, sz;
vector<int> t;

void recalc(int v, int h) { t[v] = (h % 2 == 1) ? (t[2 * v] | t[2 * v + 1]) : (t[2 * v] ^ t[2 * v + 1]); }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int m;
    cin >> n >> m;
    sz = 1 << n;
    t.assign(2 * sz, 0);
    for (int i = 0; i < sz; i++) cin >> t[sz + i];
    for (int v = sz - 1; v >= 1; v--) recalc(v, n - __lg(v));
    while (m--) {
        int p, b;
        cin >> p >> b;
        int v = sz + p - 1;
        t[v] = b;
        for (v /= 2; v >= 1; v /= 2) recalc(v, n - __lg(v));
        cout << t[1] << '\n';
    }
}
