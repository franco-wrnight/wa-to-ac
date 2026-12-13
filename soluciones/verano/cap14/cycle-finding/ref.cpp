// CSES 1197 — Cycle Finding (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<array<ll, 3>> e(m);
    for (auto& [a, b, c] : e) cin >> a >> b >> c;
    // todas las distancias en 0: como un nodo fuente virtual unido a todos (encuentra ciclos
    // negativos en cualquier parte del grafo, no solo los alcanzables desde 1)
    vector<ll> dist(n + 1, 0);
    vector<int> padre(n + 1, 0);
    int x = -1;
    for (int it = 0; it < n; it++) {
        x = -1;
        for (auto [a, b, c] : e)
            if (dist[a] + c < dist[b]) {
                dist[b] = dist[a] + c;
                padre[b] = a;
                x = b;
            }
        if (x == -1) break;
    }
    if (x == -1) {
        cout << "NO\n";
        return 0;
    }
    for (int i = 0; i < n; i++) x = padre[x];  // retroceder n veces cae dentro del ciclo
    vector<int> c = {x};
    for (int v = padre[x]; v != x; v = padre[v]) c.push_back(v);
    c.push_back(x);
    reverse(c.begin(), c.end());
    cout << "YES\n";
    for (size_t i = 0; i < c.size(); i++) cout << c[i] << " \n"[i + 1 == c.size()];
}
