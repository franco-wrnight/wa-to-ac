// CSES 1090 — Ferris Wheel (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll x;
    cin >> n >> x;
    vector<ll> p(n);
    for (auto &v : p) cin >> v;
    sort(p.begin(), p.end());
    int i = 0, j = n - 1, ans = 0;
    while (i <= j) {
        if (i < j && p[i] + p[j] <= x) i++;  // el más liviano acompaña al más pesado
        j--;
        ans++;
    }
    cout << ans << '\n';
}
