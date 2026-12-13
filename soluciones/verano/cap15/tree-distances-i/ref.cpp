// CSES 1132 — Tree Distances I (referencia)
// La distancia máxima desde v es la distancia a uno de los extremos del diámetro.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n;
vector<vector<int>> g;

vector<int> bfs(int s) {
    vector<int> d(n + 1, -1);
    queue<int> q;
    d[s] = 0;
    q.push(s);
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        for (int w : g[v])
            if (d[w] < 0) d[w] = d[v] + 1, q.push(w);
    }
    return d;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    g.assign(n + 1, {});
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        g[a].push_back(b);
        g[b].push_back(a);
    }
    auto d1 = bfs(1);
    int a = max_element(d1.begin() + 1, d1.end()) - d1.begin();
    auto da = bfs(a);
    int b = max_element(da.begin() + 1, da.end()) - da.begin();
    auto db = bfs(b);
    for (int v = 1; v <= n; v++) cout << max(da[v], db[v]) << " \n"[v == n];
}
