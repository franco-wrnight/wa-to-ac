// CSES 2193 — Polygon Lattice Points (referencia: Pick + gcd por lado)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> x(n), y(n);
    for (int i = 0; i < n; i++) cin >> x[i] >> y[i];
    __int128 a2 = 0;  // dos veces el área con signo
    ll b = 0;         // puntos en el borde
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;
        a2 += (__int128)x[i] * y[j] - (__int128)x[j] * y[i];
        b += gcd(llabs(x[j] - x[i]), llabs(y[j] - y[i]));
    }
    if (a2 < 0) a2 = -a2;
    // Pick: A = I + B/2 - 1  =>  I = (2A - B + 2) / 2
    ll interior = (ll)((a2 - b + 2) / 2);
    cout << interior << ' ' << b << '\n';
}
