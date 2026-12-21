// https://codeforces.com/problemset/problem/1/A
#include <bits/stdc++.h>
using namespace std;

#if defined(LOCAL) && __has_include("debug.h")  // CPH y Code Runner no pasan -I lib: ahí dbg no imprime
#include "debug.h"
#else
#define dbg(...)
#endif

using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    ll n, m, a;
    cin >> n >> m >> a;
    ll ans = ((n + a - 1) / a) * ((m + a - 1) / a);

    cout << ans << '\n';

}
