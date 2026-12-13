// CSES 1617 — Bit Strings (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll MOD = 1e9 + 7;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    ll ans = 1;
    for (int i = 0; i < n; i++) ans = ans * 2 % MOD;
    cout << ans << '\n';
}
