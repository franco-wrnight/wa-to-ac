// Codeforces 1201C — Maximum Median (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll k;
    cin >> n >> k;
    vector<ll> a(n);
    for (auto& v : a) cin >> v;
    sort(a.begin(), a.end());
    // costo(M) = sum max(0, M - a_i) sobre la mitad superior; buscamos el mayor M con costo <= k
    auto alcanza = [&](ll M) {
        ll costo = 0;
        for (int i = n / 2; i < n && a[i] < M; i++) {
            costo += M - a[i];
            if (costo > k) return false;
        }
        return true;
    };
    ll lo = a[n / 2], hi = a[n / 2] + k + 1;  // alcanza(lo) verdadero, alcanza(hi) falso
    while (hi - lo > 1) {
        ll mid = lo + (hi - lo) / 2;
        if (alcanza(mid)) lo = mid;
        else hi = mid;
    }
    cout << lo << '\n';
}
