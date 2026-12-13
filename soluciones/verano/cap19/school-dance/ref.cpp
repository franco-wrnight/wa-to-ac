// CSES 1696 — School Dance (referencia: emparejamiento bipartito con caminos aumentantes, Kuhn)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, m, k;
vector<vector<int>> adj;
vector<int> pareja_de_nina, visto;
int ronda = 0;

bool aumentar(int u) {
    for (int v : adj[u]) {
        if (visto[v] == ronda) continue;
        visto[v] = ronda;
        if (!pareja_de_nina[v] || aumentar(pareja_de_nina[v])) {
            pareja_de_nina[v] = u;
            return true;
        }
    }
    return false;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m >> k;
    adj.assign(n + 1, {});
    for (int i = 0; i < k; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
    }
    pareja_de_nina.assign(m + 1, 0);
    visto.assign(m + 1, 0);
    int r = 0;
    for (int u = 1; u <= n; u++) {
        ronda++;
        r += aumentar(u);
    }
    cout << r << '\n';
    for (int v = 1; v <= m; v++)
        if (pareja_de_nina[v]) cout << pareja_de_nina[v] << ' ' << v << '\n';
}
