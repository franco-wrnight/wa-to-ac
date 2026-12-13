// CSES 1069 — Repetitions (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    cin >> s;
    ll best = 1, cur = 1;
    for (size_t i = 1; i < s.size(); i++) {
        cur = s[i] == s[i - 1] ? cur + 1 : 1;
        best = max(best, cur);
    }
    cout << best << '\n';
}
