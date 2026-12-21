// https://cses.fi/problemset/task/1070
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

    ll n;
    cin >> n;

    if (n == 2 || n == 3) {
        cout << "NO SOLUTION\n";
        return 0;
    }

    for (ll i = 2; i <= n; i += 2) {
        cout << i << ' ';
    }
    for (ll i = 1; i <= n; i += 2) {
        cout << i << (i + 2 <= n ? ' ' : '\n');
    }

}
