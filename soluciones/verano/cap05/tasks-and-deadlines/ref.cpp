// CSES 1630 — Tasks and Deadlines (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> a(n);
    ll sd = 0;
    for (int i = 0; i < n; i++) {
        ll d;
        cin >> a[i] >> d;
        sd += d;
    }
    sort(a.begin(), a.end());  // las cortas primero minimizan la suma de tiempos de término
    ll t = 0, sf = 0;
    for (ll x : a) t += x, sf += t;
    cout << sd - sf << '\n';
}
