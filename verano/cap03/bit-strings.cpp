// https://cses.fi/problemset/task/1617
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

    ll ans = 1;
    int n;
    cin >> n;

    ll exp = 2;
    for(int i = 0; i < n; i++){
        ans = (ans * exp) % 1000000007;
    }


    cout << ans << "\n";

}
