// CSES 1740 — Intersection Points (referencia: barrido por x + Fenwick sobre y)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const int OFF = 1000001, SZ = 2000003;

int bit[SZ + 1];
void upd(int i, int v) { for (; i <= SZ; i += i & -i) bit[i] += v; }
int pre(int i) { int s = 0; for (; i > 0; i -= i & -i) s += bit[i]; return s; }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    // evento (x, tipo, a, b): tipo 0 = entra horizontal en y=a, 1 = vertical [a, b], 2 = sale horizontal
    vector<array<int, 4>> ev;
    for (int i = 0; i < n; i++) {
        int x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        if (y1 == y2) {
            ev.push_back({x1, 0, y1, 0});
            ev.push_back({x2, 2, y1, 0});
        } else {
            ev.push_back({x1, 1, y1, y2});
        }
    }
    sort(ev.begin(), ev.end());
    ll ans = 0;
    for (auto& [x, t, a, b] : ev) {
        if (t == 0) upd(a + OFF, 1);
        else if (t == 2) upd(a + OFF, -1);
        else ans += pre(b + OFF) - pre(a + OFF - 1);
    }
    cout << ans << '\n';
}
