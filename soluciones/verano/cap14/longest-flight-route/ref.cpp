// CSES 1680 — Longest Flight Route (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> adj(n + 1);
    vector<int> grado(n + 1, 0);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        grado[b]++;
    }
    // Kahn: orden topológico de todo el grafo
    vector<int> orden;
    for (int v = 1; v <= n; v++)
        if (!grado[v]) orden.push_back(v);
    for (size_t i = 0; i < orden.size(); i++)
        for (int v : adj[orden[i]])
            if (--grado[v] == 0) orden.push_back(v);
    // largo[v] = máx ciudades en un camino 1 → v (0 = inalcanzable)
    vector<int> largo(n + 1, 0), padre(n + 1, 0);
    largo[1] = 1;
    for (int u : orden) {
        if (!largo[u]) continue;
        for (int v : adj[u])
            if (largo[u] + 1 > largo[v]) largo[v] = largo[u] + 1, padre[v] = u;
    }
    if (!largo[n]) {
        cout << "IMPOSSIBLE\n";
        return 0;
    }
    vector<int> c;
    for (int v = n; v; v = padre[v]) c.push_back(v);
    reverse(c.begin(), c.end());
    cout << c.size() << '\n';
    for (size_t i = 0; i < c.size(); i++) cout << c[i] << " \n"[i + 1 == c.size()];
}
