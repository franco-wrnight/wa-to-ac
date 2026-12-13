// CSES 2413 — Counting Towers (referencia)
// a[i] = torres de altura i cuya fila de arriba es un bloque de ancho 2 (que puede seguir
// creciendo), b[i] = torres cuya fila de arriba son dos bloques de ancho 1.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll MOD = 1'000'000'007;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    vector<int> ns(t);
    for (auto& n : ns) cin >> n;
    int N = *max_element(ns.begin(), ns.end());
    vector<ll> a(N + 1), b(N + 1);
    a[1] = b[1] = 1;
    for (int i = 2; i <= N; i++) {
        a[i] = (2 * a[i - 1] + b[i - 1]) % MOD;
        b[i] = (a[i - 1] + 4 * b[i - 1]) % MOD;
    }
    for (int n : ns) cout << (a[n] + b[n]) % MOD << '\n';
}
