// CSES 1749 — List Removals (referencia)
// Fenwick con un 1 en cada posición viva; el k-ésimo vivo se busca bajando por potencias de 2.
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> x(n + 1), bit(n + 1, 0);
    for (int i = 1; i <= n; i++) cin >> x[i];
    for (int i = 1; i <= n; i++) {
        bit[i]++;
        int j = i + (i & -i);
        if (j <= n) bit[j] += bit[i];
    }
    int LOG = 1;
    while ((1 << LOG) <= n) LOG++;
    for (int it = 0; it < n; it++) {
        int k;
        cin >> k;
        int pos = 0;
        for (int b = LOG; b >= 0; b--) {
            int nx = pos + (1 << b);
            if (nx <= n && bit[nx] < k) {
                pos = nx;
                k -= bit[nx];
            }
        }
        pos++;
        cout << x[pos] << " \n"[it == n - 1];
        for (int i = pos; i <= n; i += i & -i) bit[i]--;
    }
}
