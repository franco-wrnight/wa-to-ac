// https://cses.fi/problemset/task/1071
#include <bits/stdc++.h>
using namespace std;

#if defined(LOCAL) && __has_include("debug.h")  // CPH y Code Runner no pasan -I lib: ahí dbg no imprime
#include "debug.h"
#else
#define dbg(...)
#endif

using ll = long long;

int main() {
    ll t;
    cin >> t;
    ll y;
    ll x;
    ll answ = 1;
    while(t--){
        cin >> y >> x;
        ll k = max(y,x);
        if (k % 2 == 0) answ = (y < k) ? (k - 1) * (k - 1) + y : k * k - x + 1;
        else answ = (x < k) ? (k - 1) * (k - 1) + x : k * k - y + 1;
        cout << answ << '\n';
    }
    ios::sync_with_stdio(false);
    cin.tie(nullptr);


}
