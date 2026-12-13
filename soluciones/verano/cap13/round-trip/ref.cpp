// CSES 1669 — Round Trip (referencia)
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
    vector<int> padre(n + 1, -1), it(n + 1, 0);
    for (int s = 1; s <= n; s++) {
        if (padre[s] != -1) continue;
        padre[s] = 0;
        vector<int> st = {s};  // DFS iterativo con padre
        while (!st.empty()) {
            int u = st.back();
            if (it[u] == (int)adj[u].size()) {
                st.pop_back();
                continue;
            }
            int v = adj[u][it[u]++];
            if (v == padre[u]) continue;
            if (padre[v] == -1) {
                padre[v] = u;
                st.push_back(v);
            } else {
                // v ya está en la pila (en un grafo no dirigido no hay aristas cruzadas): ciclo
                vector<int> c = {v};
                for (int x = u; x != v; x = padre[x]) c.push_back(x);
                c.push_back(v);
                cout << c.size() << '\n';
                for (size_t i = 0; i < c.size(); i++) cout << c[i] << " \n"[i + 1 == c.size()];
                return 0;
            }
        }
    }
    cout << "IMPOSSIBLE\n";
}
