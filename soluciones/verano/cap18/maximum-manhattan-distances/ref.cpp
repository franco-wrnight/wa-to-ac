// CSES 3410 — Maximum Manhattan Distances (referencia: rotar a (x+y, x-y))
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    ll mnu = LLONG_MAX, mxu = LLONG_MIN, mnv = LLONG_MAX, mxv = LLONG_MIN;
    string out;
    for (int i = 0; i < n; i++) {
        ll x, y;
        cin >> x >> y;
        ll u = x + y, v = x - y;
        mnu = min(mnu, u), mxu = max(mxu, u), mnv = min(mnv, v), mxv = max(mxv, v);
        out += to_string(max(mxu - mnu, mxv - mnv)) + '\n';
    }
    cout << out;
}
