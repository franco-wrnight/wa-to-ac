// CSES 1695 — Police Chase (referencia: flujo máximo con capacidad 1 en ambos sentidos + corte mínimo)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> cap(n + 1, vector<int>(n + 1, 0));
    vector<vector<int>> adj(n + 1);
    vector<pair<int, int>> calles(m);
    for (auto& [a, b] : calles) {
        cin >> a >> b;
        cap[a][b]++, cap[b][a]++;
        adj[a].push_back(b), adj[b].push_back(a);
    }
    // Edmonds–Karp: cada BFS aumenta 1; el flujo es a lo más grado(1) <= n
    auto bfs = [&](vector<int>& par) {
        fill(par.begin(), par.end(), 0);
        par[1] = -1;
        queue<int> q;
        q.push(1);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            for (int v : adj[u])
                if (!par[v] && cap[u][v] > 0) par[v] = u, q.push(v);
        }
        return par[n] != 0;
    };
    vector<int> par(n + 1);
    while (bfs(par))
        for (int v = n; v != 1; v = par[v]) cap[par[v]][v]--, cap[v][par[v]]++;
    // par != 0 marca lo alcanzable desde 1 en el residual
    vector<pair<int, int>> corte;
    for (auto [a, b] : calles)
        if ((par[a] != 0) != (par[b] != 0)) corte.push_back({a, b});
    cout << corte.size() << '\n';
    for (auto [a, b] : corte) cout << a << ' ' << b << '\n';
}
