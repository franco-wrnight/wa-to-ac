// Codeforces 474B — Worms (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> p(n + 1, 0);  // p[i] = etiqueta del último gusano del montón i
    for (int i = 1; i <= n; i++) {
        ll a;
        cin >> a;
        p[i] = p[i - 1] + a;
    }
    int m;
    cin >> m;
    while (m--) {
        ll q;
        cin >> q;
        // primer i con p[i] >= q (lower_bound a mano: con -D_GLIBCXX_DEBUG el de std es O(n))
        int lo = 0, hi = n;  // p[lo] < q <= p[hi]
        while (hi - lo > 1) {
            int mid = (lo + hi) / 2;
            if (p[mid] >= q) hi = mid;
            else lo = mid;
        }
        cout << hi << '\n';
    }
}
