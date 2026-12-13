// CSES 1194 — Monsters (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n, m;
vector<string> g;
const int dx[] = {-1, 1, 0, 0}, dy[] = {0, 0, -1, 1};
const char dc[] = "UDLR";

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m;
    g.resize(n);
    for (auto& f : g) cin >> f;
    const int INF = INT_MAX;
    vector<int> dm(n * m, INF), da(n * m, INF), de(n * m, -1);
    queue<int> q;
    int sa = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) {
            if (g[i][j] == 'M') dm[i * m + j] = 0, q.push(i * m + j);
            if (g[i][j] == 'A') sa = i * m + j;
        }
    // 1) BFS multi-origen: cuándo llega el primer monstruo a cada celda
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        int x = u / m, y = u % m;
        for (int d = 0; d < 4; d++) {
            int nx = x + dx[d], ny = y + dy[d];
            if (nx < 0 || ny < 0 || nx >= n || ny >= m || g[nx][ny] == '#') continue;
            int v = nx * m + ny;
            if (dm[v] == INF) dm[v] = dm[u] + 1, q.push(v);
        }
    }
    // 2) BFS mío, pisando solo celdas a las que llego estrictamente antes que cualquier monstruo
    da[sa] = 0;
    q.push(sa);
    int fin = -1;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        int x = u / m, y = u % m;
        if (x == 0 || y == 0 || x == n - 1 || y == m - 1) {
            fin = u;
            break;
        }
        for (int d = 0; d < 4; d++) {
            int nx = x + dx[d], ny = y + dy[d];
            if (nx < 0 || ny < 0 || nx >= n || ny >= m || g[nx][ny] == '#') continue;
            int v = nx * m + ny;
            if (da[v] != INF || da[u] + 1 >= dm[v]) continue;
            da[v] = da[u] + 1, de[v] = d;
            q.push(v);
        }
    }
    if (fin == -1) {
        cout << "NO\n";
        return 0;
    }
    string camino;
    for (int u = fin; u != sa;) {
        int d = de[u];
        camino += dc[d];
        u = (u / m - dx[d]) * m + (u % m - dy[d]);
    }
    reverse(camino.begin(), camino.end());
    cout << "YES\n" << camino.size() << '\n' << camino << '\n';
}
