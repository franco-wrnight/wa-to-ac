// CSES 2431 — Digit Queries (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    while (q--) {
        ll k;
        cin >> k;
        ll d = 1, cnt = 9, first = 1;  // bloque de números con d dígitos: cnt números desde first
        while (k > d * cnt) {           // con k <= 10^18 se corta en d <= 17: d * cnt <= 1.6·10^18 cabe en ll
            k -= d * cnt;
            d++;
            cnt *= 10;
            first *= 10;
        }
        ll num = first + (k - 1) / d;
        string s = to_string(num);
        cout << s[(k - 1) % d] << '\n';
    }
}
