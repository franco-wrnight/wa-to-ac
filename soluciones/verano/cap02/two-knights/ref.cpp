// CSES 1072 — Two Knights (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    for (ll k = 1; k <= n; k++) {
        ll sq = k * k;
        cout << sq * (sq - 1) / 2 - 4 * (k - 1) * (k - 2) << '\n';
    }
}
