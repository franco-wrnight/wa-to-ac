// CSES 1094 — Increasing Array (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    ll mx = 0, ans = 0;
    for (int i = 0; i < n; i++) {
        ll x;
        cin >> x;
        mx = max(mx, x);
        ans += mx - x;
    }
    cout << ans << '\n';
}
