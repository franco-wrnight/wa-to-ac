// https://cses.fi/problemset/task/2431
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
    map<char, int> mp;
        int q;
        cin >> q;
        while (q--) {
            ll k;
            cin >> k;
            ll digits = 1;
            ll start = 1;
            ll block = 9;
            while (k > block) {
                k -= block;
                ++digits;
                start *= 10;
                block = 9LL * digits * start;
            }
            ll number = start + (k - 1) / digits;
            int position = (k - 1) % digits;

            string s = to_string(number);
            cout << s[position] << '\n';
        }
}
