// CSES 1195 — Flight Discount (referencia)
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
        ll c;
        cin >> a >> b >> c;
        adj[a].push_back({b, c});
    }
    // estado (nodo, k): k = 1 si ya usé el cupón
    const ll INF = LLONG_MAX;
    vector<array<ll, 2>> dist(n + 1, {INF, INF});
    // set como cola de prioridad (en modo debug, priority_queue revisa el heap entero en cada push)
    set<tuple<ll, int, int>> pq;
    auto relajar = [&](int v, int k, ll d) {
        if (d >= dist[v][k]) return;
        if (dist[v][k] != INF) pq.erase({dist[v][k], v, k});
        dist[v][k] = d;
        pq.insert({d, v, k});
    };
    relajar(1, 0, 0);
    while (!pq.empty()) {
        auto [d, u, k] = *pq.begin();
        pq.erase(pq.begin());
        for (auto [v, c] : adj[u]) {
            relajar(v, k, d + c);
            if (!k) relajar(v, 1, d + c / 2);
        }
    }
    cout << min(dist[n][0], dist[n][1]) << '\n';
}
