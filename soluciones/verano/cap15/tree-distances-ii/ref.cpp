// CSES 1133 — Tree Distances II (referencia)
// Rerooting: res[c] = res[p] + n - 2·tam(c). Recorrido iterativo (un camino de 2·10^5 no cabe en la pila).
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<int>> g(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        g[a].push_back(b);
        g[b].push_back(a);
    }
    vector<int> orden, par(n + 1, 0), dep(n + 1, 0);
    orden.reserve(n);
    orden.push_back(1);
    for (int i = 0; i < (int)orden.size(); i++) {
        int v = orden[i];
        for (int w : g[v])
            if (w != par[v]) par[w] = v, dep[w] = dep[v] + 1, orden.push_back(w);
    }
    vector<ll> tam(n + 1, 1), res(n + 1, 0);
    for (int i = n - 1; i > 0; i--) tam[par[orden[i]]] += tam[orden[i]];
    for (int v = 1; v <= n; v++) res[1] += dep[v];
    for (int i = 1; i < n; i++) {
        int c = orden[i];
        res[c] = res[par[c]] + n - 2 * tam[c];
    }
    for (int v = 1; v <= n; v++) cout << res[v] << " \n"[v == n];
}
