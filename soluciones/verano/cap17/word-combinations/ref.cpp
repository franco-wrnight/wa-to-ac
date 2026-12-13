// CSES 1731 — Word Combinations (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll MOD = 1e9 + 7;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    int k;
    cin >> s >> k;
    vector<array<int, 26>> nxt(1);
    vector<char> fin(1, 0);
    nxt[0].fill(0);
    for (int i = 0; i < k; i++) {
        string w;
        cin >> w;
        int u = 0;
        for (char ch : w) {
            int c = ch - 'a';
            if (!nxt[u][c]) {
                nxt[u][c] = nxt.size();
                nxt.push_back({});
                nxt.back().fill(0);
                fin.push_back(0);
            }
            u = nxt[u][c];
        }
        fin[u] = 1;
    }
    int n = s.size();
    vector<ll> dp(n + 1, 0);  // dp[i] = formas de armar s[i..n)
    dp[n] = 1;
    for (int i = n - 1; i >= 0; i--) {
        int u = 0;
        for (int j = i; j < n; j++) {
            u = nxt[u][s[j] - 'a'];
            if (!u) break;
            if (fin[u]) dp[i] = (dp[i] + dp[j + 1]) % MOD;
        }
    }
    cout << dp[0] << '\n';
}
