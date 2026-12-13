// CSES 1717 — Christmas Party (referencia)
// Desarreglos: D_n = (n - 1)(D_{n-1} + D_{n-2}), D_1 = 0, D_2 = 1.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll MOD = 1e9 + 7;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    ll a = 1, b = 0;  // D_0, D_1
    for (int i = 2; i <= n; i++) {
        ll c = (i - 1) * ((a + b) % MOD) % MOD;
        a = b, b = c;
    }
    cout << b << '\n';
}
