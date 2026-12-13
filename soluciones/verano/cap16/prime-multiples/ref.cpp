// CSES 2185 — Prime Multiples (referencia)
// Inclusión-exclusión sobre los 2^k subconjuntos; si el producto supera n, el término es 0.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ll n;
    int k;
    cin >> n >> k;
    vector<ll> a(k);
    for (ll& x : a) cin >> x;
    ll ans = 0;
    for (int mask = 1; mask < (1 << k); mask++) {
        ll prod = 1;
        bool grande = false;
        for (int i = 0; i < k && !grande; i++)
            if (mask >> i & 1) {
                if (prod > n / a[i]) grande = true;  // prod·a[i] > n sin multiplicar
                else prod *= a[i];
            }
        if (grande) continue;
        ans += (__builtin_popcount(mask) & 1) ? n / prod : -(n / prod);
    }
    cout << ans << '\n';
}
