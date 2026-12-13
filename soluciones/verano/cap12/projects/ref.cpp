// CSES 1140 — Projects (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<array<ll, 3>> p(n);  // {fin, inicio, ganancia}
    for (auto& [b, a, g] : p) cin >> a >> b >> g;
    sort(p.begin(), p.end());
    vector<ll> fin(n), dp(n + 1, 0);
    for (int i = 0; i < n; i++) fin[i] = p[i][0];
    for (int i = 0; i < n; i++) {
        // j = cantidad de proyectos que terminan estrictamente antes de que empiece el i
        int lo = 0, hi = i;  // fin[0..i) está ordenado; busco el primero >= inicio
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (fin[mid] < p[i][1]) lo = mid + 1;
            else hi = mid;
        }
        int j = lo;
        dp[i + 1] = max(dp[i], dp[j] + p[i][2]);
    }
    cout << dp[n] << '\n';
}
