// CSES 1084 — Apartments (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    ll k;
    cin >> n >> m >> k;
    vector<ll> a(n), b(m);
    for (auto &x : a) cin >> x;
    for (auto &x : b) cin >> x;
    sort(a.begin(), a.end());
    sort(b.begin(), b.end());
    int i = 0, j = 0, ans = 0;
    while (i < n && j < m) {
        if (b[j] < a[i] - k) j++;        // departamento demasiado chico para todos los que quedan
        else if (b[j] > a[i] + k) i++;   // ningún departamento que queda le sirve a este postulante
        else ans++, i++, j++;
    }
    cout << ans << '\n';
}
