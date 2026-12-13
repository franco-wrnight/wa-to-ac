// CSES 1641 — Sum of Three Values (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll x;
    cin >> n >> x;
    vector<pair<ll, int>> a(n);  // {valor, posición original}
    for (int i = 0; i < n; i++) cin >> a[i].first, a[i].second = i + 1;
    sort(a.begin(), a.end());
    for (int i = 0; i < n; i++) {
        int j = i + 1, k = n - 1;
        while (j < k) {
            ll s = a[i].first + a[j].first + a[k].first;
            if (s == x) {
                cout << a[i].second << ' ' << a[j].second << ' ' << a[k].second << '\n';
                return 0;
            }
            if (s < x) j++;
            else k--;
        }
    }
    cout << "IMPOSSIBLE\n";
}
