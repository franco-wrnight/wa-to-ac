// CSES 1081 — Common Divisors (referencia)
// Para cada d de mayor a menor, cuántos x son múltiplos de d. Suma armónica: O(X log X).
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> x(n);
    for (int& v : x) cin >> v;
    int X = *max_element(x.begin(), x.end());
    vector<int> cnt(X + 1, 0);
    for (int v : x) cnt[v]++;
    for (int d = X; d >= 1; d--) {
        int k = 0;
        for (int m = d; m <= X && k < 2; m += d) k += cnt[m];
        if (k >= 2) {
            cout << d << '\n';
            return 0;
        }
    }
}
