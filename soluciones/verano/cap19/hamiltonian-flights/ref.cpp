// CSES 1690 — Hamiltonian Flights (referencia: DP sobre subconjuntos de las ciudades intermedias)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using ull = unsigned long long;
const ull MOD = 1e9 + 7;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<ull>> cnt(n, vector<ull>(n, 0));  // cnt[a][b] = vuelos a → b (puede haber repetidos)
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        cnt[a - 1][b - 1]++;
    }
    int k = n - 2;  // ciudades intermedias 1..n-2 (0-indexado) ↔ bits 0..k-1
    if (k == 0) {
        cout << cnt[0][1] % MOD << '\n';
        return 0;
    }
    // dp[s][j]: rutas desde la ciudad 0 que visitan exactamente las intermedias de s y terminan en j
    vector<unsigned> dp((size_t)(1 << k) * k, 0);
    for (int s = 1; s < (1 << k); s++) {
        for (int j = 0; j < k; j++) {
            if (!(s >> j & 1)) continue;
            int t = s ^ (1 << j);
            ull acc = 0;
            if (t == 0) acc = cnt[0][j + 1];
            else {
                const unsigned* fila = &dp[(size_t)t * k];
                for (int r = t; r; r &= r - 1) {
                    int i = __builtin_ctz(r);
                    acc += fila[i] * cnt[i + 1][j + 1];
                }
            }
            dp[(size_t)s * k + j] = acc % MOD;
        }
    }
    ull ans = 0;
    int full = (1 << k) - 1;
    for (int j = 0; j < k; j++) ans = (ans + dp[(size_t)full * k + j] * cnt[j + 1][n - 1]) % MOD;
    cout << ans << '\n';
}
