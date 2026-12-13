// CSES 1073 — Towers (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    multiset<int> topes;  // el cubo de arriba de cada torre
    for (int i = 0; i < n; i++) {
        int k;
        cin >> k;
        auto it = topes.upper_bound(k);  // la torre con el menor tope estrictamente mayor
        if (it != topes.end()) topes.erase(it);
        topes.insert(k);
    }
    cout << topes.size() << '\n';
}
