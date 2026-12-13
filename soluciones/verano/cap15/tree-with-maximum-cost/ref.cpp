// Codeforces 1092F — Tree with Maximum Cost (referencia)
// Rerooting con pesos: cost[c] = cost[p] + A - 2·S(c), con S(c) la suma de a en el subárbol de c.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> a(n + 1);
    ll A = 0;
    for (int i = 1; i <= n; i++) cin >> a[i], A += a[i];
    vector<vector<int>> g(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    vector<int> orden{1}, par(n + 1, 0);
    vector<ll> dep(n + 1, 0);
    for (int i = 0; i < (int)orden.size(); i++) {
        int v = orden[i];
        for (int w : g[v])
            if (w != par[v]) par[w] = v, dep[w] = dep[v] + 1, orden.push_back(w);
    }
    vector<ll> S(a), cost(n + 1, 0);
    for (int i = n - 1; i > 0; i--) S[par[orden[i]]] += S[orden[i]];
    for (int v = 1; v <= n; v++) cost[1] += dep[v] * a[v];
    ll best = cost[1];
    for (int i = 1; i < n; i++) {
        int c = orden[i];
        cost[c] = cost[par[c]] + A - 2 * S[c];
        best = max(best, cost[c]);
    }
    cout << best << '\n';
}
