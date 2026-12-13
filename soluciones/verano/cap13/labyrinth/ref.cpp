// CSES 1193 — Labyrinth (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<string> g(n);
    for (auto& f : g) cin >> f;
    const int dx[] = {-1, 1, 0, 0}, dy[] = {0, 0, -1, 1};
    const char dc[] = "UDLR";
    vector<int> de(n * m, -1);  // dirección con la que llegué a cada celda (-1 = no visitada)
    int sa = 0, sb = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) {
            if (g[i][j] == 'A') sa = i * m + j;
            if (g[i][j] == 'B') sb = i * m + j;
        }
    queue<int> q;
    q.push(sa);
    de[sa] = 4;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        int x = u / m, y = u % m;
        for (int d = 0; d < 4; d++) {
            int nx = x + dx[d], ny = y + dy[d];
            if (nx < 0 || ny < 0 || nx >= n || ny >= m || g[nx][ny] == '#') continue;
            int v = nx * m + ny;
            if (de[v] != -1) continue;
            de[v] = d;
            q.push(v);
        }
    }
    if (de[sb] == -1) {
        cout << "NO\n";
        return 0;
    }
    string camino;
    for (int u = sb; u != sa;) {
        int d = de[u];
        camino += dc[d];
        u = (u / m - dx[d]) * m + (u % m - dy[d]);
    }
    reverse(camino.begin(), camino.end());
    cout << "YES\n" << camino.size() << '\n' << camino << '\n';
}
