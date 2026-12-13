// CSES 1688 — Company Queries II (referencia)
// LCA con binary lifting. Como e_i < i, las profundidades salen en orden sin DFS.
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    const int LOG = 18;  // 2^18 > 2·10^5
    vector<array<int, LOG>> up(n + 1);
    vector<int> dep(n + 1, 0);
    up[1].fill(1);  // la raíz apunta a sí misma
    for (int i = 2; i <= n; i++) {
        cin >> up[i][0];
        dep[i] = dep[up[i][0]] + 1;
        for (int k = 1; k < LOG; k++) up[i][k] = up[up[i][k - 1]][k - 1];
    }
    while (q--) {
        int a, b;
        cin >> a >> b;
        if (dep[a] < dep[b]) swap(a, b);
        int d = dep[a] - dep[b];
        for (int k = 0; k < LOG; k++)
            if (d >> k & 1) a = up[a][k];
        if (a != b) {
            for (int k = LOG - 1; k >= 0; k--)
                if (up[a][k] != up[b][k]) a = up[a][k], b = up[b][k];
            a = up[a][0];
        }
        cout << a << '\n';
    }
}
