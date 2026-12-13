// CSES 1139 — Distinct Colors (referencia)
// DSU on tree (sack): cada nodo hereda los conteos de su hijo más pesado y agrega los livianos.
// Es small to large con un arreglo de conteos en vez de sets: O(n log n). Todo iterativo.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> c(n + 1);
    for (int i = 1; i <= n; i++) cin >> c[i];
    {  // comprimir colores a 0..k-1 ordenando pares (color, nodo)
        vector<pair<int, int>> v(n);
        for (int i = 1; i <= n; i++) v[i - 1] = {c[i], i};
        sort(v.begin(), v.end());
        int k = -1;
        for (int i = 0; i < n; i++) {
            if (i == 0 || v[i].first != v[i - 1].first) k++;
            c[v[i].second] = k;
        }
    }
    vector<vector<int>> g(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        g[a].push_back(b);
        g[b].push_back(a);
    }
    vector<int> orden{1}, par(n + 1, 0);
    for (int i = 0; i < (int)orden.size(); i++) {
        int v = orden[i];
        for (int w : g[v])
            if (w != par[v]) par[w] = v, orden.push_back(w);
    }
    vector<int> tam(n + 1, 1), heavy(n + 1, 0);
    for (int i = n - 1; i > 0; i--) tam[par[orden[i]]] += tam[orden[i]];
    for (int i = 1; i < n; i++) {
        int v = orden[i], p = par[v];
        if (!heavy[p] || tam[v] > tam[heavy[p]]) heavy[p] = v;
    }
    // preorden: tin[v]..tin[v]+tam[v]-1 es el subárbol de v
    vector<int> tin(n + 1), seq(n);
    {
        vector<int> st{1};
        int t = 0;
        while (!st.empty()) {
            int v = st.back();
            st.pop_back();
            tin[v] = t;
            seq[t++] = c[v];
            for (int w : g[v])
                if (w != par[v]) st.push_back(w);
        }
    }
    vector<int> cnt(n, 0), ans(n + 1);
    int distintos = 0;
    auto add = [&](int x) { distintos += cnt[x]++ == 0; };
    auto rem = [&](int x) { distintos -= --cnt[x] == 0; };
    // pila de (v, keep, etapa)
    vector<array<int, 3>> st{{1, 1, 0}};
    while (!st.empty()) {
        auto [v, keep, etapa] = st.back();
        st.pop_back();
        if (etapa == 0) {
            st.push_back({v, keep, 1});
            if (heavy[v]) st.push_back({heavy[v], 1, 0});
            for (int w : g[v])
                if (w != par[v] && w != heavy[v]) st.push_back({w, 0, 0});
        } else {
            for (int w : g[v])
                if (w != par[v] && w != heavy[v])
                    for (int i = tin[w]; i < tin[w] + tam[w]; i++) add(seq[i]);
            add(c[v]);
            ans[v] = distintos;
            if (!keep)
                for (int i = tin[v]; i < tin[v] + tam[v]; i++) rem(seq[i]);
        }
    }
    for (int v = 1; v <= n; v++) cout << ans[v] << " \n"[v == n];
}
