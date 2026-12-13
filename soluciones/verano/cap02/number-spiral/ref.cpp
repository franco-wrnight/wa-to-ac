// CSES 1071 — Number Spiral (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        ll y, x;
        cin >> y >> x;
        ll k = max(y, x), ans;
        // capa k: va de (k-1)^2 + 1 a k^2. k par: empieza en (1, k) y baja; k impar: en (k, 1) y avanza.
        if (k % 2 == 0) ans = (y < k) ? (k - 1) * (k - 1) + y : k * k - x + 1;
        else ans = (x < k) ? (k - 1) * (k - 1) + x : k * k - y + 1;
        cout << ans << '\n';
    }
}
