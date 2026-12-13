// CSES 1619 — Restaurant Customers (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> ev;
    ev.reserve(2 * n);
    for (int i = 0; i < n; i++) {
        int a, b;
        cin >> a >> b;
        ev.push_back({a, +1});
        ev.push_back({b, -1});
    }
    sort(ev.begin(), ev.end());
    int cur = 0, ans = 0;
    for (auto [t, d] : ev) ans = max(ans, cur += d);
    cout << ans << '\n';
}
