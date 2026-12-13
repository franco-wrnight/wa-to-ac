// CSES 1202 — Investigation (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll MOD = 1e9 + 7;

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
    const ll INF = LLONG_MAX;
    vector<ll> dist(n + 1, INF), cnt(n + 1, 0);
    vector<int> mn(n + 1, 0), mx(n + 1, 0);
    vector<char> listo(n + 1, 0);
    // set como cola de prioridad (en modo debug, priority_queue revisa el heap entero en cada push)
    set<pair<ll, int>> pq;
    dist[1] = 0, cnt[1] = 1;
    pq.insert({0, 1});
    while (!pq.empty()) {
        auto [d, u] = *pq.begin();
        pq.erase(pq.begin());
        listo[u] = 1;
        for (auto [v, c] : adj[u]) {
            if (listo[v]) continue;  // con c >= 1 nunca mejora a uno ya definitivo
            ll nd = d + c;
            if (nd < dist[v]) {
                if (dist[v] != INF) pq.erase({dist[v], v});
                dist[v] = nd, cnt[v] = cnt[u], mn[v] = mn[u] + 1, mx[v] = mx[u] + 1;
                pq.insert({nd, v});
            } else if (nd == dist[v]) {
                cnt[v] = (cnt[v] + cnt[u]) % MOD;
                mn[v] = min(mn[v], mn[u] + 1);
                mx[v] = max(mx[v], mx[u] + 1);
            }
        }
    }
    cout << dist[n] << ' ' << cnt[n] << ' ' << mn[n] << ' ' << mx[n] << '\n';
}
