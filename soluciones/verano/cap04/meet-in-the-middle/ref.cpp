// CSES 1628 — Meet in the Middle (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<ll> sumas(const vector<ll> &v) {  // todas las sumas de subconjuntos, ordenadas (merge)
    vector<ll> s = {0};
    for (ll x : v) {
        vector<ll> con(s.size()), res(2 * s.size());
        for (size_t i = 0; i < s.size(); i++) con[i] = s[i] + x;
        merge(s.begin(), s.end(), con.begin(), con.end(), res.begin());
        s.swap(res);
    }
    return s;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll x;
    cin >> n >> x;
    vector<ll> t(n);
    for (auto &v : t) cin >> v;
    vector<ll> a = sumas(vector<ll>(t.begin(), t.begin() + n / 2));
    vector<ll> b = sumas(vector<ll>(t.begin() + n / 2, t.end()));
    // a creciente, b decreciente con dos punteros
    ll ans = 0;
    size_t i = 0;
    ll j = (ll)b.size() - 1;
    while (i < a.size() && j >= 0) {
        ll s = a[i] + b[j];
        if (s < x) i++;
        else if (s > x) j--;
        else {
            ll ca = 0, cb = 0, va = a[i], vb = b[j];
            while (i < a.size() && a[i] == va) i++, ca++;
            while (j >= 0 && b[j] == vb) j--, cb++;
            ans += ca * cb;
        }
    }
    cout << ans << '\n';
}
