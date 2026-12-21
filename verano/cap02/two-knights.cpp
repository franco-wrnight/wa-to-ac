// https://cses.fi/problemset/task/1072
#include <bits/stdc++.h>
using namespace std;

#if defined(LOCAL) && __has_include("debug.h")  // CPH y Code Runner no pasan -I lib: ahí dbg no imprime
#include "debug.h"
#else
#define dbg(...)
#endif

using ll = long long;

void foo(ll n){
    for (ll k = 1; k <= n; k++) {
        ll squares = k * k;
        ll total = squares * (squares - 1) / 2;
        ll attacking = 4 * (k - 1) * (k - 2);
        cout << total - attacking << "\n";
    }
}


int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ll n;

    cin >> n;
    foo(n);

}
