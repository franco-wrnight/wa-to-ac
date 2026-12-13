// CSES 1163 — Traffic Lights (referencia)
// Offline al revés: con todos los semáforos puestos, se sacan del último al primero. Al sacar
// uno, sus dos tramos vecinos se funden en uno, así que el máximo solo puede crecer.
// (La versión del libro con set + multiset también pasa; esta es más rápida.)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int x, n;
    cin >> x >> n;
    vector<int> p(n);
    for (auto& v : p) cin >> v;
    vector<int> orden(n);  // índices de los semáforos ordenados por posición
    iota(orden.begin(), orden.end(), 0);
    sort(orden.begin(), orden.end(), [&](int a, int b) { return p[a] < p[b]; });
    int m = n + 2;
    vector<int> pts(m), donde(n);  // pts = {0, posiciones ordenadas, x}; donde[i] = índice de p[i]
    pts[0] = 0, pts[m - 1] = x;
    for (int r = 0; r < n; r++) pts[r + 1] = p[orden[r]], donde[orden[r]] = r + 1;
    vector<int> izq(m), der(m);  // lista doblemente enlazada sobre los índices de pts
    int mejor = 0;
    for (int i = 0; i < m; i++) {
        izq[i] = i - 1, der[i] = i + 1;
        if (i > 0) mejor = max(mejor, pts[i] - pts[i - 1]);
    }
    vector<int> ans(n);
    for (int i = n - 1; i >= 0; i--) {
        ans[i] = mejor;
        int k = donde[i];
        int a = izq[k], b = der[k];
        der[a] = b, izq[b] = a;
        mejor = max(mejor, pts[b] - pts[a]);
    }
    for (int i = 0; i < n; i++) cout << ans[i] << (i + 1 < n ? ' ' : '\n');
}
