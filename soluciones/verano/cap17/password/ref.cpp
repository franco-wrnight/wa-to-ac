// Codeforces 126B — Password (referencia, función prefijo)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    cin >> s;
    int n = s.size();
    vector<int> pi(n, 0);
    for (int i = 1; i < n; i++) {
        int k = pi[i - 1];
        while (k > 0 && s[i] != s[k]) k = pi[k - 1];
        if (s[i] == s[k]) k++;
        pi[i] = k;
    }
    // ¿algún borde de largo L aparece en el medio? sí si L <= max(pi[1..n-2])
    int mid = 0;
    for (int i = 1; i + 1 < n; i++) mid = max(mid, pi[i]);
    int L = pi[n - 1];
    while (L > 0 && L > mid) L = pi[L - 1];
    if (L == 0) cout << "Just a legend\n";
    else cout << s.substr(0, L) << '\n';
}
