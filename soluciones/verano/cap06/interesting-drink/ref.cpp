// Codeforces 706B — Interesting drink (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> x(n);
    for (auto& v : x) cin >> v;
    sort(x.begin(), x.end());
    int q;
    cin >> q;
    while (q--) {
        ll m;
        cin >> m;
        // upper_bound a mano: con -D_GLIBCXX_DEBUG std::upper_bound revisa el orden en O(n)
        int lo = -1, hi = n;  // x[lo] <= m < x[hi]
        while (hi - lo > 1) {
            int mid = (lo + hi) / 2;
            if (x[mid] <= m) lo = mid;
            else hi = mid;
        }
        cout << hi << '\n';
    }
}
