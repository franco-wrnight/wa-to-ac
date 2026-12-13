// CSES 1070 — Permutations (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    if (n == 2 || n == 3) {
        cout << "NO SOLUTION\n";
        return 0;
    }
    string out;
    for (int i = 2; i <= n; i += 2) out += to_string(i) + ' ';
    for (int i = 1; i <= n; i += 2) out += to_string(i) + ' ';
    out.back() = '\n';
    cout << out;
}
