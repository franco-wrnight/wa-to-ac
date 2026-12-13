// CSES 2101 — New Roads Queries (referencia)
// DSU con unión por tamaño y SIN compresión de caminos: cada arista del bosque guarda el día
// en que se hizo la unión, y la respuesta es el máximo día en el camino entre a y b.
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<int> p(n + 1), sz(n + 1, 1), dia(n + 1, 0);
    iota(p.begin(), p.end(), 0);
    auto find = [&](int x) {
        while (p[x] != x) x = p[x];
        return x;
    };
    for (int d = 1; d <= m; d++) {
        int a, b;
        cin >> a >> b;
        a = find(a), b = find(b);
        if (a == b) continue;
        if (sz[a] < sz[b]) swap(a, b);
        p[b] = a;
        sz[a] += sz[b];
        dia[b] = d;
    }
    while (q--) {
        int a, b;
        cin >> a >> b;
        if (find(a) != find(b)) {
            cout << -1 << '\n';
            continue;
        }
        // ancestros de a con el máximo día acumulado desde a
        vector<pair<int, int>> anc;
        for (int x = a, mx = 0;; x = p[x]) {
            anc.push_back({x, mx});
            if (p[x] == x) break;
            mx = max(mx, dia[x]);
        }
        int res = -1;
        for (int x = b, mx = 0;; x = p[x]) {
            bool hit = false;
            for (auto [y, my] : anc)
                if (y == x) {
                    res = max(mx, my);
                    hit = true;
                    break;
                }
            if (hit) break;
            mx = max(mx, dia[x]);
        }
        cout << res << '\n';
    }
}
