// CSES 1141 — Playlist (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> k(n);
    for (auto& v : k) cin >> v;
    // comprimir: canción -> id en [0, n) (los k_i llegan a 10^9, no sirven de índice directo)
    vector<int> orden(n), id(n);
    iota(orden.begin(), orden.end(), 0);
    sort(orden.begin(), orden.end(), [&](int a, int b) { return k[a] < k[b]; });
    for (int i = 0; i < n; i++)
        id[orden[i]] = (i > 0 && k[orden[i]] == k[orden[i - 1]]) ? id[orden[i - 1]] : i;
    vector<int> ultimo(n, -1);  // última posición donde apareció cada canción
    int l = 0, ans = 0;
    for (int r = 0; r < n; r++) {
        if (ultimo[id[r]] >= l) l = ultimo[id[r]] + 1;
        ultimo[id[r]] = r;
        ans = max(ans, r - l + 1);
    }
    cout << ans << '\n';
}
