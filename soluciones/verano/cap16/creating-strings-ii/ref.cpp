// CSES 1715 — Creating Strings II (referencia)
// n! / (c_a! · c_b! · ... · c_z!) con factoriales e inversos módulo p.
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
    string s;
    cin >> s;
    int n = s.size();
    vector<ll> f(n + 1, 1);
    for (int i = 1; i <= n; i++) f[i] = f[i - 1] * i % MOD;
    array<int, 26> c{};
    for (char ch : s) c[ch - 'a']++;
    ll ans = f[n];
    for (int k : c) ans = ans * pw(f[k], MOD - 2) % MOD;
    cout << ans << '\n';
}
