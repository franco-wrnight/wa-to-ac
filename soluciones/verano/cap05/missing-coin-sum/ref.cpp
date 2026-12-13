// CSES 2183 — Missing Coin Sum (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> x(n);
    for (auto &v : x) cin >> v;
    sort(x.begin(), x.end());
    ll s = 0;  // se puede formar todo [1, s]
    for (ll c : x) {
        if (c > s + 1) break;
        s += c;
    }
    cout << s + 1 << '\n';
}
