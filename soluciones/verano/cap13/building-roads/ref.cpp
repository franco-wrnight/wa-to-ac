// CSES 1666 — Building Roads (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    vector<char> vis(n + 1, 0);
    vector<int> rep;  // un representante por componente
    for (int s = 1; s <= n; s++) {
        if (vis[s]) continue;
        rep.push_back(s);
        vis[s] = 1;
        vector<int> st = {s};  // DFS iterativo: un camino de 10^5 nodos revienta la pila
        while (!st.empty()) {
            int u = st.back();
            st.pop_back();
            for (int v : adj[u])
                if (!vis[v]) vis[v] = 1, st.push_back(v);
        }
    }
    cout << rep.size() - 1 << '\n';
    for (size_t i = 1; i < rep.size(); i++) cout << rep[i - 1] << ' ' << rep[i] << '\n';
}
