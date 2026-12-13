// AtCoder EDPC I — Coins (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<double> dp(n + 1, 0.0);  // dp[j] = prob. de j caras con las monedas vistas
    dp[0] = 1.0;
    for (int i = 1; i <= n; i++) {
        double p;
        cin >> p;
        for (int j = i; j >= 0; j--) dp[j] = dp[j] * (1 - p) + (j ? dp[j - 1] * p : 0.0);
    }
    double ans = 0;
    for (int j = n / 2 + 1; j <= n; j++) ans += dp[j];
    cout << fixed << setprecision(12) << ans << '\n';
}
