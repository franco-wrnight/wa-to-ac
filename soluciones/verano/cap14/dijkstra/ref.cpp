// Codeforces 20C — Dijkstra? (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, ll>>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        ll w;
        cin >> a >> b >> w;
        adj[a].push_back({b, w});
        adj[b].push_back({a, w});
    }
    const ll INF = LLONG_MAX;
    vector<ll> dist(n + 1, INF);
    vector<int> padre(n + 1, 0);
    // set como cola de prioridad (en modo debug, priority_queue revisa el heap entero en cada push)
    set<pair<ll, int>> pq;
    dist[1] = 0;
    pq.insert({0, 1});
    while (!pq.empty()) {
        auto [d, u] = *pq.begin();
        pq.erase(pq.begin());
        for (auto [v, w] : adj[u])
            if (d + w < dist[v]) {
                if (dist[v] != INF) pq.erase({dist[v], v});
                dist[v] = d + w, padre[v] = u;
                pq.insert({dist[v], v});
            }
    }
    if (dist[n] == INF) {
        cout << -1 << '\n';
        return 0;
    }
    vector<int> c;
    for (int v = n; v != 1; v = padre[v]) c.push_back(v);
    c.push_back(1);
    reverse(c.begin(), c.end());
    for (size_t i = 0; i < c.size(); i++) cout << c[i] << " \n"[i + 1 == c.size()];
}
