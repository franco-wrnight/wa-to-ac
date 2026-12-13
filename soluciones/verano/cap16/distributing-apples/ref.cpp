// CSES 1716 — Distributing Apples (referencia)
// Estrellas y barras: C(n + m - 1, m) con factoriales e inversos módulo p.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll MOD = 1e9 + 7;

ll pw(ll b, ll e) {
    ll r = 1;
    for (b %= MOD; e; e >>= 1, b = b * b % MOD)
        if (e & 1) r = r * b % MOD;
    return r;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    int N = n + m - 1;
    vector<ll> f(N + 1, 1);
    for (int i = 1; i <= N; i++) f[i] = f[i - 1] * i % MOD;
    cout << f[N] * pw(f[m], MOD - 2) % MOD * pw(f[n - 1], MOD - 2) % MOD << '\n';
}
