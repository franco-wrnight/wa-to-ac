// CSES 1068 — Weird Algorithm (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ll n;
    cin >> n;
    while (true) {
        cout << n;
        if (n == 1) break;
        cout << ' ';
        n = n % 2 ? 3 * n + 1 : n / 2;
    }
    cout << '\n';
}
